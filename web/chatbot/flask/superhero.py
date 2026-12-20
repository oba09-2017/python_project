from flask import Flask, flash, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({"message": "Superhero assemble"})


heroes = [
    {
        "name": "flash",
        "powers": ["Super Speed", "Accelerated Perception,", "Phasing"],
        "age": 28,
        "message": "Hello, World! i am Flash🌎🌍🌏",
        "real_name": "Barry Allen",
    },
    {
        "name": "Spiderman",
        "powers": ["Wall-Crawling", "Super Strength", "Spider-Sense", "Agility"],
        "age": 18,
        "message": "Hello, World! i am spiderman🌎🌍🌏",
        "real_name": "Peter parker",
    },
    {
        "name": "Iron",
        "powers": ["Repulsor Rays", "Super Strength", "Weapons Systems"],
        "age": 18,
        "message": "Hello, World! i am Iron_man🌎🌍🌏",
        "real_name": "Tony Stark",
    }

    
    
]


@app.route("/superheroes")
def get_heroes():
    return jsonify(heroes)


@app.route("/spiderman")
def get_spiderman():
    return jsonify(heroes[1])


@app.route("/flash")
def get_flash():
    return jsonify(heroes[0])



@app.route("/Iron_man")
def get_iron_man():
    return jsonify(heroes[2])


if __name__ == "__main__":
    app.run(debug=True)
