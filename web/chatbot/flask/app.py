from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Hello, World! i am spiderman🌎🌍🌏"})


@app.route("/kitchen")
def kitchen():
    return jsonify({
        "message": "Welcome to the the kitchen"
    })


@app.route("/gameroom")
def gaming_room():
    return jsonify({
        "message": "Welcome to the gaming room"
    })

@app.route("/gym")
def gym():
    return jsonify({
        "message": "Welcome to the gym"
    })

@app.route("/spiderman")
def get_spiderman():
    return jsonify({
        "name": "Spiderman",
        "powers": ["Wall-Crawling", "Super Strength", "Spider-Sense", "Agility"],
        "age": 18,
    })




if __name__ == "__main__":
    app.run(debug=True)