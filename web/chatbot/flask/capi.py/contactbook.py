from flask import Flask, jsonify, request
import json

 

contacts = []
 
app = Flask(__name__)
 
with open("capi.py/contactbook.json", "r") as file:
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
    
        with open("capi.py/contactbook.json", "w") as file:
            json.dump(contacts, file, indent=4)
    
        print(new_contact)
        return jsonify({
            "message": "contact created successfully"
        })

@app.put("/contacts/<int:id>")
def update_contact(id):
    
    updated_contact = request.json
    
    for contact in contacts:
        if contact["id"] == id:

            contact.update(updated_contact)

            with open("capi.py/contactbook.json", "w") as file:
                json.dump(contacts, file, indent=4)
            
            return jsonify({
                "message": "Contact updated successfully",
                "updated_contact": contact
            })
            
            
    return jsonify({
        "message": "Contact not found"
    })
        

@app.patch("/contacts/<int:id>")
def update_by_id_patch(id):
    
    updated = request.get_json()
    
    for contact in contacts:
        if contact["id"] == id:
            if "id" in updated:
                contact["id"] = updated["id"]
            if "name" in updated:
                contact["name"] = updated["name"]
            if "gender" in updated:
                contact["gender"] = updated["gender"]
            if "phone" in updated:
                contact["phone"] = updated["phone"]

            with open("capi.py/contactbook.json", "w") as file:
                json.dump(contacts, file, indent=4)
                
            return jsonify({
            "message": "contact updated", "new_contact": updated
        })

    return jsonify({
        "message": "contact not found"
    })

@app.delete("/contacts/<int:id>")
def delete_contact(id):
    for contact in contacts:
        if contact["id"] == id:
            contacts.remove(contact)
            with open("capi.py/contactbook.json", "w") as file:
                json.dump(contacts, file, indent=4)
            return jsonify({
                "message": "contact deleted successfully", "contact_id" : id
            })
    return jsonify({
        "message": "contact not found"
    })









if __name__ == "__main__":
    app.run( debug=True)