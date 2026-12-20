from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

df = pd.read_csv("f1.csv")
dr = df.to_dict(orient="records")

@app.route("/")
def home():
    return jsonify({
      "message": "Welcome to the formula one API🥰"  
    })


@app.route("/drivers")
def drivers():
    return jsonify({
        "drivers": dr,  
    })



if __name__ == "__main__":
    app.run(
        debug=True
    )