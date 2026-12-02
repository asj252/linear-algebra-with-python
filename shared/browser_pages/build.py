"""Build a relocatable JupyterLite site from explicitly selected book editions."""
import argparse
import ast
import base64
import codecs
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import pickle
import re
import shutil
import subprocess
import sysconfig
import tarfile
import tempfile
import warnings
import zipfile

import joblib
import nbformat
import numpy as np
from scipy.io import loadmat
from sklearn.utils import Bunch
import yaml

import assets

HERE = Path(__file__).resolve().parent
VERSION = "1.0.0"
PACKAGES = {"numpy", "matplotlib", "scipy", "sklearn", "sympy", "networkx", "pandas", "ipywidgets", "plotly"}
IMAGE = re.compile(r'(?:!\[[^\]]*\]\(|<img[^>]*?src=["\']|\{(?:figure|image)\}\s+)([^)\s"\'>]+)')
BADGE = re.compile(r'!\[([^\]]*)\]\(https://(?:colab\.research\.google\.com/assets/colab-badge|mybinder\.org/badge_logo)\.svg\)')


def wheel(directory, name, files):
    """Create a deterministic local-data wheel, including its PEP 427 RECORD."""
    info = f"{name}-{VERSION}.dist-info"
    content = {f"{name}/{path}": data for path, data in files.items()}
    content.setdefault(f"{name}/__init__.py", b"")
    content[f"{info}/METADATA"] = f"Metadata-Version: 2.1\nName: {name}\nVersion: {VERSION}\n".encode()
    content[f"{info}/WHEEL"] = b"Wheel-Version: 1.0\nRoot-Is-Purelib: true\nTag: py3-none-any\n"
    record = io.StringIO()
    writer = csv.writer(record, lineterminator="\n")
    dest = directory / f"{name}-{VERSION}-py3-none-any.whl"
    with zipfile.ZipFile(dest, "w") as out:
        def add(path, data):
            item = zipfile.ZipInfo(path, date_time=(2020, 1, 1, 0, 0, 0))
            item.compress_type = zipfile.ZIP_DEFLATED
            out.writestr(item, data)
        for path, data in sorted(content.items()):
            if isinstance(data, Path):
                data = data.read_bytes()
            add(path, data)
            digest = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).decode().rstrip("=")
            writer.writerow([path, "sha256=" + digest, len(data)])
        path = f"{info}/RECORD"
        writer.writerow([path, "", ""])
        add(path, record.getvalue().encode())


def news_splits(path):
    # Match sklearn.datasets.load_files: sorted classes/files, followed by shuffle(random_state=0).
    documents = {"train": {}, "test": {}}
    with tarfile.open(path, "r|gz") as archive:
        for item in archive:
            if item.isfile():
                folder, category, filename = item.name.split("/")
                split = folder.removeprefix("20news-bydate-")
                documents[split][(category, filename)] = archive.extractfile(item).read().decode("latin1")
    result = {}
    for split, items in documents.items():
        ordered = sorted(items)
        classes = sorted({category for category, _ in ordered})
        labels = {name: index for index, name in enumerate(classes)}
        order = np.random.RandomState(0).permutation(len(ordered))
        paths = [ordered[index] for index in order]
        result[split] = Bunch(data=[items[key] for key in paths], target_names=classes,
            target=np.array([labels[category] for category, _ in paths]), DESCR=None,
            filenames=np.array([f"20news-bydate-{split}/{category}/{name}" for category, name in paths]))
    return result


def dataset_wheels(cache, index):
    splits = news_splits(cache / "20news-bydate.tar.gz")
    news = codecs.encode(pickle.dumps(splits, protocol=4), "zlib_codec")
    faces = loadmat(cache / "olivettifaces.mat")["faces"].T.copy()
    out = io.BytesIO()
    joblib.dump(faces, out, compress=6, protocol=4)
    for key, filename, binary in (("newsgroups", "20news-bydate_py3.pkz", news),
                                  ("olivetti", "olivetti_py3.pkz", out.getvalue())):
        wheel(index, "book_dataset_" + key, {filename: binary,
            "manifest.json": json.dumps({"cache": filename}).encode(), "NOTICE.md": HERE / "NOTICE.md"})


def notebooks(edition):
    config = yaml.safe_load((edition / "myst.yml").read_text(encoding="utf-8"))
    def walk(toc):
        for item in toc:
            if isinstance(item, dict):
                name = item.get("file", "")
                if name.endswith(".ipynb"):
                    path = (edition / name).resolve()
                    if not path.is_relative_to(edition):
                        raise ValueError(f"Invalid table of contents path: {name}")
                    yield path
                yield from walk(item.get("children", []))
    return list(walk(config["project"]["toc"]))


def notebook_modules(book):
    modules = set()
    source = "\n".join(cell.source for cell in book.cells if cell.cell_type == "code")
    for cell in book.cells:
        if cell.cell_type != "code":
            continue
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SyntaxWarning)
            for node in ast.walk(ast.parse(cell.source)):
                if isinstance(node, ast.Import):
                    modules.update(name.name.split(".")[0] for name in node.names)
                elif isinstance(node, ast.ImportFrom):
                    modules.add((node.module or "").split(".")[0])
    modules &= PACKAGES
    if "sklearn" in modules:
        modules.remove("sklearn")
        modules.add("scikit-learn")
    if "FigureWidget" in source:
        modules.add("ipywidgets")
    if "fetch_20newsgroups" in source:
        dataset = "newsgroups"
    elif "fetch_olivetti_faces" in source:
        dataset = "olivetti"
    else:
        dataset = None
    return sorted(modules), dataset


def stage_notebook(root, contents, source):
    code = source.parent.name
    book = nbformat.read(source, as_version=4)
    modules, dataset = notebook_modules(book)
    for cell in book.cells:
        if cell.cell_type == "code":
            cell.outputs = []
            cell.execution_count = None
        if cell.cell_type != "markdown":
            continue
        cell.source = BADGE.sub(r"\1", cell.source)
        for ref in IMAGE.findall(cell.source):
            if "://" in ref or ref.startswith(("data:", "attachment:")):
                continue
            path = (source.parent / ref).resolve()
            if not path.is_relative_to(root) or not path.is_file():
                raise ValueError(f"{source.name}: unresolved image {ref}")
            target = contents / path.relative_to(root)
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists():
                shutil.copyfile(path, target)
    book.metadata.pop("widgets", None)
    book.metadata["kernelspec"] = {"name": "python", "language": "python", "display_name": "Python (Pyodide)"}
    if any(cell.cell_type == "code" for cell in book.cells):
        messages = {"en": "# Run this cell first to load this notebook's browser packages.",
                    "tc": "# 請先執行此格以載入本篇所需的瀏覽器套件。",
                    "sc": "# 请先运行此格以加载本篇所需的浏览器软件包。"}
        setup = (messages[code] + "\nimport piplite\n"
                 f"await piplite.install('book_runtime=={VERSION}', deps=False)\n"
                 "from book_runtime import initialize\n"
                 f"await initialize({modules!r}, {code!r}, {dataset!r})")
        book.cells.insert(0, nbformat.v4.new_code_cell(setup, id="browser-setup"))
    dest = contents / source.relative_to(root)
    dest.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(book, dest)


def build(args):
    root, output, cache = args.root.resolve(), args.output.resolve(), args.cache.resolve()
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise ValueError(f"Use a new or empty output directory to avoid mixing published editions: {output}")
    editions = list(dict.fromkeys(args.editions))
    selected = [path for code in editions for path in notebooks(root / code)]
    if not selected:
        raise ValueError("The selected edition has no published notebooks.")
    print(f"Staging {len(selected)} notebooks for {', '.join(editions)}", flush=True)
    pyodide = assets.prepare(cache, editions)
    with tempfile.TemporaryDirectory(prefix="book-lite-") as temp:
        stage = Path(temp)
        index = stage / "pypi"
        index.mkdir()
        contents = stage / "contents"
        for source in selected:
            stage_notebook(root, contents, source)
        for entry in assets.wheel_records():
            shutil.copyfile(cache / entry["file"], index / entry["file"])
        wheel(index, "book_runtime", {"__init__.py": HERE / "runtime.py", "figure_output.py": HERE / "figure_output.py"})
        for code in set(editions) & {"tc", "sc"}:
            name = "NotoSansCJK" + code + "-Regular.otf"
            wheel(index, "book_font_" + code, {name: cache / name, "OFL.txt": cache / assets.FONT_LICENSE})
        dataset_wheels(cache, index)
        runtime = stage / "static" / "pyodide"
        runtime.mkdir(parents=True)
        for filename, _ in assets.runtime_files(pyodide):
            shutil.copyfile(pyodide / filename, runtime / filename)
        config = {"jupyter-config-data": {"exposeAppInBrowser": "true", "litePluginSettings": {
            "@jupyterlite/pyodide-kernel-extension:kernel": {"disablePyPIFallback": True}}}}
        (stage / "jupyter-lite.json").write_text(json.dumps(config), encoding="utf-8")
        exe = Path(sysconfig.get_path("scripts")) / ("jupyter-lite.exe" if os.name == "nt" else "jupyter-lite")
        subprocess.run([str(exe), "build", "--apps=lab", "--no-sourcemaps",
                        "--contents", str(contents), "--output-dir", str(output)], cwd=stage, check=True)
    shutil.copyfile(HERE / "NOTICE.md", output / "NOTICE.md")
    print(f"Published {len(selected)} notebooks to {output}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--editions", nargs="+", choices=["en", "tc", "sc"], required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--cache", type=Path, default=Path("_build/browser-assets"))
    build(parser.parse_args())
