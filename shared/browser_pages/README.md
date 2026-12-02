# JupyterLite book editions

## Book pages and GitHub Pages

The Pages workflow builds the MyST reader and JupyterLite into the same site. Each notebook in the table of contents gets **Run on this page** and **Open full notebook**. The first control loads an editor when opened. The second opens the matching file in a separate tab. Use **Run → Run All Cells** on first launch to initialize the kernel.

To connect an existing MyST HTML export, place its files in `_site/en/`, build JupyterLite into `_site/lite/`, then run `python shared/browser_pages/book_links.py --site _site --editions en`. Build MyST with `BASE_URL` matching the hosted edition, for example `/linear-algebra-with-python/en`. The workflow obtains the site prefix from GitHub Pages. The application needs only static files served over HTTPS or localhost.

## Build the notebook environment locally

From the repository root, use Python 3.12 and install the host dependencies. The build reads the selected MyST tables of contents and copies referenced local figures. The output is a complete static JupyterLite application with the Pyodide kernel and JupyterLab widget extensions.

```sh
python -m pip install -r shared/browser_pages/requirements.txt
python shared/browser_pages/build.py --root . --editions en --output _site/lite
python -m http.server 8000 --directory _site
```

Open [the first English chapter](http://localhost:8000/lite/lab/index.html?path=en%2FEN_Chap1_Set.ipynb). The `path` parameter uses the edition directory and original notebook filename. For several editions, pass their directory names together after `--editions`. The output can be hosted at a subpath, including on GitHub Pages. Use HTTPS or localhost so the browser can register JupyterLite's service worker for virtual file access. Standard static hosting headers suffice. The build requires a new or empty output directory. Each deployment contains only the selected editions.

Each executable notebook starts with a setup cell. Run that cell first, or select **Run → Run All Cells**. Following a kernel restart, run the setup cell again. It loads the packages used in the chapter, registers the Chinese font where required, and prepares the relevant bundled dataset in the kernel filesystem. Plotly figures use the built-in MIME renderer. FigureWidget uses the local anywidget and Jupyter widget extensions for two-way Python callbacks. Source code cell IDs are preserved. The browser copies have clean execution counts and outputs. The document's Colab and Binder links remain available as text links. JupyterLite saves edits to that browser's local storage.

The build fetches public upstream assets into `_build/browser-assets/`. Pass `--cache PATH` to reuse a prewarmed directory. To prewarm only, run `python shared/browser_pages/assets.py --cache PATH --editions en`. The Pyodide 314.0.4 lockfile and wheel hashes pin the scientific runtime. The remaining wheel URLs and hashes are in [wheels.json](wheels.json). The build obtains each dataset from scikit-learn's published URL, verifies its checksum, then converts it to the cache format consumed by the original loader. Each data wheel is requested only by its experiment. [Data and font attribution](NOTICE.md)

All runtime packages, widget frontend code, notebook figures, fonts and datasets required by these chapters are included in the generated site. Running the book does not require a Jupyter server. Memory-intensive examples use the resources available to that browser tab. The service worker needs storage access for filesystem operations such as saving an SVG. Each reader can download an edited notebook or generated file from the JupyterLab file browser.
