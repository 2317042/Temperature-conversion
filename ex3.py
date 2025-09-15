from flask import Flask, jsonify, request, render_template

app = Flask(__name__, template_folder=".")

@app.route("/")
def home():
    return render_template("ex3.html")

@app.route("/api/convert", methods=["POST"])
def convert_temp():
    data = request.get_json() or {}
    value = data.get("value")
    unit_from = data.get("from")
    unit_to = data.get("to")
    if value is None or unit_from is None or unit_to is None:
        return jsonify({"error":"Invalid input"}), 400

    try:
        value = float(value)
    except:
        return jsonify({"error":"Value must be numeric"}), 400

    result = None
    # Celsius to Fahrenheit
    if unit_from=="C" and unit_to=="F":
        result = (value * 9/5) + 32
    # Fahrenheit to Celsius
    elif unit_from=="F" and unit_to=="C":
        result = (value - 32) * 5/9
    # Celsius to Kelvin
    elif unit_from=="C" and unit_to=="K":
        result = value + 273.15
    # Kelvin to Celsius
    elif unit_from=="K" and unit_to=="C":
        result = value - 273.15
    # Fahrenheit to Kelvin
    elif unit_from=="F" and unit_to=="K":
        result = (value - 32) * 5/9 + 273.15
    # Kelvin to Fahrenheit
    elif unit_from=="K" and unit_to=="F":
        result = (value - 273.15) * 9/5 + 32
    else:
        result = value  # same unit

    return jsonify({"result": round(result,2)})

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
