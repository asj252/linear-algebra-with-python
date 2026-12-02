"""Initialize the Pyodide kernel for the modules and assets used by one notebook."""
import importlib.resources
import json
import shutil
from pathlib import Path


async def initialize(modules, edition, dataset):
    import piplite
    import pyodide_js

    for name in modules:
        if name in {"numpy", "matplotlib", "pandas", "scipy", "scikit-learn", "sympy", "networkx"}:
            await pyodide_js.loadPackage(name)

    if "ipywidgets" in modules:
        # JupyterLite ships its frontend assets and its own ipykernel compatibility wheel.
        for name in ("typing-extensions==4.15.0", "ipywidgets==8.1.8",
                     "psygnal==0.15.0", "anywidget==0.9.21"):
            await piplite.install(name, deps=False)

    if "plotly" in modules:
        await pyodide_js.loadPackage("packaging")
        for name in ("narwhals==2.7.0", "plotly==6.3.0"):
            await piplite.install(name, deps=False)
        from IPython.display import display
        import plotly.io as pio
        from .figure_output import figure_data

        def show(fig, *args, **kwargs):
            display({"application/vnd.plotly.v1+json": figure_data(fig)}, raw=True)

        pio.show = show

    if edition in ("tc", "sc") and "matplotlib" in modules:
        package = "book_font_" + edition
        await piplite.install(package + "==1.0.0", deps=False)
        from matplotlib import font_manager
        font = importlib.resources.files(package) / ("NotoSansCJK" + edition + "-Regular.otf")
        font_manager.fontManager.addfont(str(font))

    if dataset:
        from sklearn.datasets import get_data_home
        package = "book_dataset_" + dataset
        await piplite.install(package + "==1.0.0", deps=False)
        files = importlib.resources.files(package)
        name = json.loads((files / "manifest.json").read_text())["cache"]
        target = Path(get_data_home()) / name
        if not target.exists():
            shutil.copyfile(files / name, target)
