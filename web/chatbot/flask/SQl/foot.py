from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({"message": "This is all the Footballers"})


Footballers = [
    {
        "name": "Cristano Ronaldo",
        "best_skill": "Ronaldo Chop",
        "trophies_won": "40",
        "Age": "41",
    },
    {
        "name": "Pele",
        "best_skill": "Cross-overs",
        "trophies_won": "30",
        "Age": "82(died)",
    },
]

@app.route("/footballers")
def get_footballers():
    return jsonify(Footballers)

if __name__ == "__main__":
    app.run(debug=True)