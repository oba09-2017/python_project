from flask import Flask, request, jsonify
import json
app = Flask(__name__)

animals = []

with open("animals/animal.json", "r") as file:
    animals = json.load(file)

@app.route("/")
def get_animals():
    return jsonify({"message": "Welcome to the Animal api"})


@app.route("/animals")
def list_animals():
    return jsonify({"animals": animals})

@app.route("/animals", methods=["POST"])
def create_animal():
    data = request.get_json(silent=True) or {}

    if not data:
        return jsonify({"message": "Request body must be JSON"}), 400

    required_fields = [
        "name",
        "species",
        "habitat",
        "continent",
        "diet",
        "speed_kmh",
        "lifespan",
        "endangered",
    ]

    missing_fields = [field for field in required_fields if field not in data]

    if missing_fields:
        return jsonify({
            "message": "Missing required fields",
            "missing_fields": missing_fields,
        }), 400

    new_animal = {
        "id": max((animal["id"] for animal in animals), default=0) + 1,
        "name": data["name"],
        "species": data["species"],
        "habitat": data["habitat"],
        "continent": data["continent"],
        "diet": data["diet"],
        "speed_kmh": data["speed_kmh"],
        "lifespan": data["lifespan"],
        "endangered": data["endangered"].lower() == "true",
    }

    animals.append(new_animal)

    return jsonify({
        "message": "Animal created successfully",
        "animal": new_animal,
    }), 201

@app.route('/animals/<int:id>')
def get_id(id):
    found_animal = None
    
    print(type(id))
    
    for animal in animals:
        if id == animal["id"]:
            found_animal = animal
    
    return jsonify({'animal': found_animal})
    
# @app.route("/animals/continent/<string:continent>")
# def get_continent(continent):
#     animals_list = []
    
#     for animal in animals:
#         print(animal["continent"])
#         if animal["continent"] == continent:
#             animals_list.append(animal)
    
#     return jsonify({
#         "animal" : animals_list,
#         "continent" : continent
#     })    
@app.route("/animals/continent/<string:continent>")
def get_animal_by_continent(continent):
    animals_by_continent = []
    for animal in animals:
        print(animal["continent"] == continent)
        print("continent", continent)
        print(animal["continent"])
        if animal["continent"] == continent:
            animals_by_continent.append(animal)

    return jsonify({
        "animals": animals_by_continent
    })

@app.route("/animals/diet")
def get_diet():
    type = request.args.get("type", default="")

    animals_by_diet = []


    for animal in animals:
        if animal["diet"].lower() == type.lower():
            animals_by_diet.append(animal)

    if len(animals_by_diet) == 0:
        return jsonify({
            "message": "No animals found",
            "animals": animals_by_diet
        })
            
    
    return jsonify({
        "animals": animals_by_diet
    })
            
@app.route("/animals/endangered")
def get_endangered_animals():
    
    Value = request.args.get("value", default="true")
    
    is_endangered = Value.lower() == "true"
    
    
    endangered_animals = []
    for animal in animals:
        if animal.get("endangered") == is_endangered:
            endangered_animals.append(animal)
    return jsonify({
        "animals": endangered_animals
    })


@app.route("/animals/fastest")
def get_animals_by_speed():
    
    limit = int(request.args.get("limit", default=5))
    
    sorted_animals = sorted(animals, key= lambda animals: animals["speed_kmh"], reverse=True)
    fastest_animals = sorted_animals[:limit]

    return jsonify({
        "animals": fastest_animals,
        "limit": limit
    })

@app.put("/animals/<int:id>")
def update_animal(id):
    
    updated_animal = request.json
    
    for animal in animals:
        if animal["id"] == id:

            animal.update(updated_animal)

            with open("animals/animal.json", "w") as file:
                json.dump(animals, file, indent=4)
            
            return jsonify({
                "message": "animal updated successfully",
                "updated_animal": animal
            })
            
            
    return jsonify({
        "message": "animal not found"
    })

@app.patch("/animals/<int:id>")
def update_by_id_patch(id):
    
    updated = request.get_json()
    
    for animal in animals:
        if animal["id"] == id:
            if "id" in updated:
                animal["id"] = updated["id"]
            if "name" in updated:
                animal["name"] = updated["name"]
            if "species" in updated:
                animal["species"] = updated["species"]
            if "habitat" in updated:
                animal["habitat"] = updated["habitat"]
            if "continent" in updated:
                animal["continent"] = updated["continent"]
            if "diet" in updated:
                animal["diet"] = updated["diet"]   
            if "speed_kmh" in updated:
                animal["speed_kmh"] = updated["speed_kmh"]
            if "lifespan" in updated:
                animal["lifespan"] = updated["lifespan"]    
            if "endangered" in updated:
                animal["endangered"] = updated["endangered"]     
            with open("animals/animal.json", "w") as file:
                json.dump(animals, file, indent=4)

            return jsonify({
            "message": "animals updated", "new_animals": updated
        })

    return jsonify({
        "message": "animals not found"
    })

@app.delete("/animals/<int:id>")
def delete_animal(id):
    for animal in animals:
        if animal["id"] == id:
            animals.remove(animal)
            with open("animals/animal.json", "w") as file:
                json.dump(animals, file, indent=4)
            return jsonify({
                "message": "animal deleted successfully", "contact_id" : id
            })
    return jsonify({
        "message": "animal not found"
    })



if __name__ == "__main__":
    app.run(debug=True)
