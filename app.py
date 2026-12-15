
from flask import Flask, render_template, request
from converter import convert_temperature

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    results = None
    error = None
    temperature = ""
    unit = "C"

    if request.method == "POST":
        temperature = request.form.get("temperature", "")
        unit = request.form.get("unit", "C")

        try:
            value = float(temperature)

            results = convert_temperature(value, unit)

        except ValueError as e:
            error = str(e)

    return render_template(
        "index.html",
        results=results,
        error=error,
        temperature=temperature,
        unit=unit
    )


if __name__ == "__main__":
    app.run(debug=True)
