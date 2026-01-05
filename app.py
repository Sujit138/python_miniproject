from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    num1 = float(data["num1"])
    num2 = float(data["num2"])
    operator = data["operator"]

    result = 0

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            return jsonify({"result": "Error: Division by zero"})

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)