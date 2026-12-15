"""Connect each MyST book page with its packaged JupyterLite notebook."""

import argparse
import json
import posixpath
import shutil
from pathlib import Path
from urllib.parse import quote

ASSETS = Path(__file__).resolve().parent
CF_WEB_ANALYTICS_SNIPPET = (
    "<!-- Cloudflare Web Analytics -->"
    "<script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
    "data-cf-beacon='{\"token\": \"d9d7a8f9f932452aa5410348a5d73c04\"}'></script>"
    "<!-- End Cloudflare Web Analytics -->"
)


def inject_analytics(entry):
    html = entry.read_text("utf-8")
    if "static.cloudflareinsights.com/beacon.min.js" in html:
        return
    if "</body>" not in html:
        raise ValueError(f"Missing HTML body in {entry}")
    entry.write_text(
        html.replace("</body>", CF_WEB_ANALYTICS_SNIPPET + "</body>", 1),
        encoding="utf-8",
    )


def attach(site, edition):
    book = site / edition
    notebooks = site / "lite" / "files" / edition
    routes = {}
    pages = json.loads((book / "myst.xref.json").read_text("utf-8"))["references"]
    for page in pages:
        if page["kind"] != "page":
            continue
        document = json.loads((book / page["data"].lstrip("/")).read_text("utf-8"))
        location = document.get("location", "").lstrip("/")
        if not location.endswith(".ipynb"):
            continue
        if not (notebooks / location).is_file():
            raise FileNotFoundError(f"Missing packaged notebook: {edition}/{location}")
        route = page["url"].strip("/")
        if not (book / route / "index.html").is_file():
            raise FileNotFoundError(f"Missing MyST page: {edition}/{route}")
        routes[route] = f"{edition}/{location}"

    if not routes:
        raise ValueError(f"No notebook pages found in {book}")
    client = (ASSETS / "book-run.mjs").read_text("utf-8")
    (book / "book-run.mjs").write_text(
        "const notebookRoutes = " + json.dumps(routes, ensure_ascii=True) + ";\n" + client,
        encoding="utf-8",
    )
    shutil.copyfile(ASSETS / "book-run.css", book / "book-run.css")
    # Include the client on the preface too, for MyST's client-side navigation.
    for page in pages:
        if page["kind"] != "page":
            continue
        route = page["url"].strip("/")
        entry = book / route / "index.html"
        html = entry.read_text("utf-8")
        if 'data-book-notebooks' not in html:
            asset = quote(posixpath.relpath("book-run", start=route or "."))
            tags = f'<script type="module" src="{asset}.mjs" data-book-notebooks></script>'
            if "</head>" not in html:
                raise ValueError(f"Missing HTML head in {entry}")
            entry.write_text(html.replace("</head>", tags + "</head>", 1), encoding="utf-8")
        inject_analytics(entry)
    print(f"{edition}: connected {len(routes)} MyST pages to JupyterLite")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", required=True, type=Path)
    parser.add_argument("--editions", nargs="+", choices=["en", "tc", "sc"], required=True)
    args = parser.parse_args()
    for selected in args.editions:
        attach(args.site, selected)
    lite_index = args.site / "lite" / "lab" / "index.html"
    if lite_index.is_file():
        inject_analytics(lite_index)
