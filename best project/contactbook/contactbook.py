from contactbook_functions import add_contact, view_contact, view_contacts, delete_contact, update_contact

 

     
# Contact book
while True:
    print("-" * 5, "Contact book", "-" * 5)
    print("Options")
    print("1. Add contact")
    print("2. view all contacts")
    print("3. Update contact")
    print("4. View single contact")
    print("5. Delete contact")
    
    choice = input("Select an option (!-5): ")
    
    match choice:
        case "1":
            add_contact()
        case "2":
            view_contacts()
        case "3":
            name = input("Enter contact to update: ")
            number = input("Enter new number: ")
            update_contact(name, number)
        case "4":
            name = input("Enter contact's name: ")
            view_contact(name)
        case "5":
            name = input("Enter name to delete: ")
            delete_contact(name)
        case _:
            print("Invalid option")

    continues = input("do you want to continue(y/n)")
    if continues == "y":
        continue
    else:
        break
