"""Serialize the chapter's figures for Plotly.js, including update-menu arguments."""
import base64
import json

import numpy as np
import plotly.io as pio


def browser_values(value):
    if isinstance(value, list):
        return [browser_values(item) for item in value]
    if isinstance(value, dict):
        if "bdata" in value and "dtype" in value:
            data = np.frombuffer(base64.b64decode(value["bdata"]), dtype=value["dtype"])
            if "shape" in value:
                data = data.reshape(tuple(int(size) for size in value["shape"].split(",")))
            return data.tolist()
        return {key: browser_values(item) for key, item in value.items()}
    return value


def figure_data(figure):
    spec = browser_values(json.loads(pio.to_json(figure)))
    for menu in spec.get("layout", {}).get("updatemenus", []):
        for button in menu.get("buttons", []):
            args = button.get("args", [])
            if button.get("method") == "update" and len(args) > 1:
                layout = args[1]
                if isinstance(layout, dict) and isinstance(layout.get("title"), str):
                    layout["title.text"] = layout.pop("title")
    return spec
