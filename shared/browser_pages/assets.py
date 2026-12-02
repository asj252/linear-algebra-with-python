"""Download and verify the assets required by the browser book."""
import argparse
import hashlib
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

PYODIDE = "314.0.4"
CDN = f"https://cdn.jsdelivr.net/pyodide/v{PYODIDE}/full/"
FILES = {
    "pyodide-lock.json": "c963d22858f6bcb8f41586a2142f03905ab370c88ea22a86a2736e95fac2a8f3",
    "pyodide.asm.mjs": "fd7a3cefa122ff6463dcf2997961eb341250e4cc4ed60281448390f0a767cca2",
    "pyodide.asm.wasm": "6c8986a8ee583401069aa403e76ee79d4633a1478ab11cea76030bc299aded9f",
    "pyodide.mjs": "c75dd73bb0c70674135f9f4ab746c9b5316e9fe027cafacb2be445e658f04c92",
    "python_stdlib.zip": "b5ca2308e9fa72eda319889a1ddf086389e9f1234ced279cc71267fe9ba56e54",
}
PACKAGE_ROOTS = ("numpy", "matplotlib", "pandas", "sympy", "networkx", "scipy", "scikit-learn",
                 "protobuf", "typing-extensions", "ipython", "jedi", "micropip", "matplotlib-inline", "pyodide-http")
FONT = "NotoSansCJKsc-Regular.otf"
FONT_LICENSE = "NotoSansCJK-OFL.txt"
FONT_HASH = "2c76254f6fc379fddfce0a7e84fb5385bb135d3e399294f6eeb6680d0365b74b"
FONT_LICENSE_HASH = "6a73f9541c2de74158c0e7cf6b0a58ef774f5a780bf191f2d7ec9cc53efe2bf2"
FONT_DIR = "https://cdn.jsdelivr.net/gh/notofonts/noto-cjk@Sans2.004/Sans/"
FONT_LICENSE_URL = (
    "https://cdn.jsdelivr.net/gh/notofonts/noto-cjk@"
    "a99a4354c68964f6bfac488d01010b1fb6d9178a/Sans/LICENSE"
)
FONT_TC = "NotoSansCJKtc-Regular.otf"
FONT_TC_URL = FONT_DIR + "OTF/TraditionalChinese/" + FONT_TC
FONT_TC_HASH = "dce08bd4fd91aa8aa76ed8fea4b694c2dfb8550f67871e326843212ddbeb88b4"


def matches(path, digest):
    if not path.is_file():
        return False
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() == digest


def obtain(url, path, digest):
    if matches(path, digest):
        return
    print(f"Downloading {url}", flush=True)
    temporary = path.with_suffix(".part")
    for attempt in range(3):
        if matches(temporary, digest):
            break
        offset = temporary.stat().st_size if temporary.exists() else 0
        request = Request(url, headers={"Range": f"bytes={offset}-"} if offset else {})
        try:
            with urlopen(request, timeout=120) as response:
                resumed = response.status == 206 and offset > 0
                if resumed and not response.headers.get("Content-Range", "").startswith(f"bytes {offset}-"):
                    raise ValueError(f"Unexpected Content-Range for {url}")
                with temporary.open("ab" if resumed else "wb") as stream:
                    while block := response.read(256 * 1024):
                        stream.write(block)
        except HTTPError as error:
            if error.code != 416 or not offset:
                raise
            # The partial file reached the end but failed its digest. Restart the download.
            temporary.unlink()
        except (URLError, TimeoutError, ConnectionError):
            if attempt == 2:
                raise
    if not matches(temporary, digest):
        raise ValueError(f"SHA-256 mismatch: {url}")
    temporary.replace(path)


def package_files(lock):
    packages = lock["packages"]
    aliases = {key.replace("_", "-"): key for key in packages}
    pending = list(PACKAGE_ROOTS)
    names = set()
    while pending:
        name = aliases[pending.pop().replace("_", "-")]
        if name in names:
            continue
        package = packages[name]
        pending.extend(package["depends"])
        names.add(name)
        yield package["file_name"], package["sha256"]


def runtime_files(folder):
    yield from FILES.items()
    lock = json.loads((folder / "pyodide-lock.json").read_text(encoding="utf-8"))
    yield from package_files(lock)


DATASETS = {
    "20news-bydate.tar.gz": ("https://ndownloader.figshare.com/files/5975967",
        "8f1b2514ca22a5ade8fbb9cfa5727df95fa587f4c87b786e15c759fa66d95610"),
    "olivettifaces.mat": ("https://ndownloader.figshare.com/files/5976027",
        "b612fb967f2dc77c9c62d3e1266e0c73d5fca46a4b8906c18e454d41af987794"),
}

def wheel_records():
    return json.loads(Path(__file__).with_name("wheels.json").read_text(encoding="utf-8"))

def prepare(cache, editions):
    pyodide = cache / "pyodide"
    pyodide.mkdir(parents=True, exist_ok=True)
    for name, digest in FILES.items():
        obtain(CDN + name, pyodide / name, digest)
    lock = json.loads((pyodide / "pyodide-lock.json").read_text(encoding="utf-8"))
    items = [(CDN + name, pyodide / name, digest) for name, digest in package_files(lock)]
    items.extend((wheel["url"], cache / wheel["file"], wheel["sha256"]) for wheel in wheel_records())
    items.extend((url, cache / name, digest) for name, (url, digest) in DATASETS.items())
    if "sc" in editions or "tc" in editions:
        items.append((FONT_LICENSE_URL, cache / FONT_LICENSE, FONT_LICENSE_HASH))
    if "sc" in editions:
        items.append((FONT_DIR + "OTF/SimplifiedChinese/" + FONT, cache / FONT, FONT_HASH))
    if "tc" in editions:
        items.append((FONT_TC_URL, cache / FONT_TC, FONT_TC_HASH))
    with ThreadPoolExecutor(6) as pool:
        for result in pool.map(lambda item: obtain(*item), items):
            pass
    return pyodide

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--editions", nargs="+", choices=["en", "tc", "sc"], default=["en"])
    args = parser.parse_args()
    prepare(args.cache, args.editions)
