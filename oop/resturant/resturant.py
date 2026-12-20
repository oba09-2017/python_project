# # Assignment:
# - Create Customer class with 3 fields: name, account, and order_history
# - add get_order_history() method on Customer class
# - create Customer object when the user enters their name and pass name and bank account to Customer class.
# - Whenever a customer pays for an order, add the order to the customer's order_history









from logic3 import Order, MenuItem, Restaurant, Customer
from bank import BankAccount
print(
    "welcome to KFC Nigeria",
    "Chose your order",
    "jollof rice",
    "Chicken Burger" ,
    "Ice cream",
    "coke",
)
# ---- SETUP ----
restaurant = Restaurant("KFC")
restaurant.add_to_menu(MenuItem("Jollof Rice", 8.50, "main"))
restaurant.add_to_menu(MenuItem("Chicken Burger", 6.00, "main"))
restaurant.add_to_menu(MenuItem("Ice Cream", 3.50, "dessert"))
restaurant.add_to_menu(MenuItem("Fanta", 3.00, "drink"))

name = input("Enter your name: ")
customer_account = BankAccount(name, "1234")
customer = Customer(name, customer_account)
customer_account.deposit(10000000000000000000000000000000000000000000000000000000000000000000.0)
order = Order(name, customer_account)

# ---- MAIN LOOP ----
while True:
    print("\nOptions:")
    print("1. Show Menu")
    print("2. Add Item")
    print("3. Remove Item") 
    print("4. View Receipt")
    print("5. Pay & Exit")
    print("6. view order history")
    print("7. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        restaurant.show_menu()

    elif choice == "2":
        restaurant.show_menu()
        try:
            item_no = int(input("Enter item number to add: ")) - 1
            order.add_item(restaurant.menu[item_no])
        except:
            print("Invalid input.")

    elif choice == "3":
        order.print_receipt()
        try:
            item_no = int(input("Enter item number to remove: ")) - 1
            order.remove_item(item_no)
        except:
            print("Invalid input.")

    elif choice == "4":
        order.print_receipt()

    elif choice == "5":
        order.print_receipt()
        order.pay()
        customer.add_to_order_history(order)
        

    elif choice == "6":
        customer.get_order_history()
    
    elif choice == "7":
        break

    else:
        print("Invalid option.")