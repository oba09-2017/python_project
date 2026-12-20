from flask import Flask, jsonify, request
import json

 

contacts = []
 
app = Flask(__name__)
 
with open("contactbook.json", "r") as file:
    contacts =json.load(file)
 
@app.route("/")
def home():
    return jsonify({"message": "who do you want to call"})

@app.route("/contacts")
def get_contacts():
    return jsonify({
        "contacts": contacts
    })

@app.route("/contacts/<int:id>")
def get_contacts_by_id(id):
    for contact in contacts:
         if contact.get("id") == id:
             return jsonify({
                 "contact": contact
             })


    return jsonify({
        "message": "contact not found"
    })

@app.route("/contacts/gender")
def get_gender():
    gender_type = request.args.get("type", default="")

    gender = []

    for contact in contacts:
        if contact["gender"].lower() == gender_type.lower():
            gender.append(contact)

    if len(gender) == 0:
        return jsonify({
            "message": "No contacts found with that gender",
            "gender": gender_type
        })
    
    return jsonify({
        "contacts": gender
    })

@app.get("/contacts")
def add_contact():
    if request.method == "GET":
        return jsonify({
        "contacts": contacts
    })

    return jsonify({
        "message": "Contact not found"
    })

@app.post("/contacts/add")
def create_contact():
    if request.method == "POST":
        new_contact = request.json
    
    
        contacts.append(new_contact)
    
        with open("contactbook.json", "w") as file:
            json.dump(contacts, file, indent=4)
    
        print(new_contact)
        return jsonify({
            "message`": "contact sucessfully found"
        })

if __name__ == "__main__":
    app.run(debug=True)