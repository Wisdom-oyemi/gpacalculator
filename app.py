from flask import Flask, jsonify, render_template, request

from gpa import SCHEMES, Student

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/schemes")
def schemes():
    return jsonify(SCHEMES)


@app.post("/api/gpa")
def gpa():
    data = request.get_json(silent=True) or {}
    try:
        points = SCHEMES[data["scheme"]]["points"]
        result = Student(data["courses"], points).calc_gpa()
    except (KeyError, TypeError):
        return jsonify(error="Request is missing or has bad fields."), 400
    except ValueError as e:
        return jsonify(error=str(e)), 400
    return jsonify(gpa=round(result, 2))


if __name__ == "__main__":
    app.run(debug=True, port=5001)