import json
contacts = {}
try:
    with open("contacts.json", "r") as file:
        contacts = json.load(file)
except FileNotFoundError:
    print("contacts does not exixt yet")


def add_contact():
    name = input("Enter name: ")
    number = input("Enter phone number: ")

    contacts[name] = number

    with open("contacts.json", "w") as file:
        json.dump(contacts, file, indent=2)
    print(f"{name} added to contacts")

def view_contacts():
    if not contacts or len(contacts) == 0:
        print("No contacts found!")
    else:
        print("Contacts")
        print("-" * 20)
        for name, number in contacts.items():
            print(f"{name}: {number}")
    
def view_contact(name):
    if name not in contacts:
        print(f"{name} not found")
    else:
        print(f"{name} found...")
        print(f"{name}: {contacts[name]}")
        
def delete_contact(name):
    if name not in contacts:
       print(f"{name} is not in contacts")
    else:
        contacts.pop(name)
        
    with open("contacts.json", "w") as file:
        json.dump(contacts, file, indent=2)
        print(f"{name} deleted.")
        
        
def update_contact(name, number):
    if name not in contacts:
        print(f"{name} does not exist in contacts")
    else:
        contacts.update({name: number})
        print(f"{name} updated!")


    
    # Add the name and number to the contacts dictionary
