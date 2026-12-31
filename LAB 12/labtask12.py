from pathlib import Path
from math import isfinite
import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)
tree = joblib.load(Path(__file__).with_name("model.pkl"))

fields = {
    "culmen_length_mm": ("Bill length", "mm", 32.1, 59.6, float),
    "culmen_depth_mm": ("Bill depth", "mm", 13.1, 21.5, float),
    "flipper_length_mm": ("Flipper length", "mm", 172, 231, int),
    "body_mass_g": ("Body mass", "g", 2700, 6300, int)
}

examples = {
    "1": ["39.1", "18.7", "181", "3750"],
    "2": ["49.9", "16.1", "213", "5400"]
}


@app.route("/", methods=["GET", "POST"])
def identify():
    sample = examples.get(request.args.get("sample"), [])
    entries = dict(zip(fields, sample))
    estimate = None
    errors = {}
    if request.method == "POST":
        entries = request.form
        readings = {}
        for key, (label, unit, low, high, convert) in fields.items():
            typed = entries.get(key, "").strip()
            try:
                value = convert(typed)
            except ValueError:
                kind = "a whole number" if convert is int else "a number"
                errors[key] = f"Enter {kind} for {label.lower()}."
                continue
            if not low <= value <= high or not isfinite(value):
                errors[key] = f"Use a value from {low} to {high} {unit}."
            else:
                readings[key] = value

        if not errors:
            bird = pd.DataFrame([readings], columns=tree.feature_names_in_)
            estimate = tree.predict(bird)[0]

    return render_template("index.html", fields=fields, entries=entries,
                           errors=errors, estimate=estimate)


if __name__ == "__main__":
    app.run(port=5050)
