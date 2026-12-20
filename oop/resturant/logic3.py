from bank import BankAccount
class Customer:
    def __init__(self, name, account):
        self.name = name
        self.account = account
        self.order_history = []

    def get_order_history(self):
        for order in self.order_history:
            print(order)

    def add_to_order_history(self, order):
        self.order_history.append(order)



class MenuItem:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def details(self):
        print(f"{self.name} ({self.category}) - €{self.price:.2f}")


class Order:
    def __init__(self, customer_name, customer_account):
        self.customer_name = customer_name
        self.customer_account = customer_account
        self.items = []
        self.is_paid = False

    def __repr__(self):
        return f"{self.customer_name}/n items: {[item.name + ': €' + str(item.price)  for item in self.items]} total: €{self.get_total():.2f}"

    def add_item(self, menu_item):
        self.items.append(menu_item)
        print(f"{menu_item.name} added to {self.customer_name}'s order.")

    def remove_item(self, item_number):
        if item_number < 0 or item_number > len(self.items) :
            print(f"{item_number} not found in order.")
        self.items.pop(item_number)
        print(f"{item_number + 1} removed from order.")
        return
    

    def get_total(self):
        return sum(item.price for item in self.items)

    def print_receipt(self):
        print("\n--- Receipt ---")
        print(f"Customer: {self.customer_name}")
        for item in self.items:
            print(f"{item.name}: €{item.price:.2f}")
        print("----------------")
        print(f"Total: €{self.get_total():.2f}")
        print("----------------")
    def pay(self):
        try:
            if self.is_paid:
                print("Order already paid.")
            else:
                self.is_paid = True
                amount = sum(item.price for item in self.items)
                self.customer_account.withdraw(amount)
                print("Payment received. Thank you!")
        except Exception as e:
            print("error: ", e)


class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu = []
        self.orders = []

    def add_to_menu(self, menu_item):
        self.menu.append(menu_item)

    def show_menu(self):
        print(f"\n--- {self.name} Menu ---")
        categories = {}
        for item in self.menu:
            categories.setdefault(item.category, []).append(item)

        for category, items in categories.items():
            print(f"\n{category.title()}:")
            for item in items:
                print(f"- {item.name}: €{item.price:.2f}")

    def show_menu_by(self, category):
        print(f"\n{category.title()} items:")
        found = False
        for item in self.menu:
            if item.category == category:
                print(f"- {item.name}: €{item.price:.2f}")
                found = True
        if not found:
            print("No items found in this category.")

    def new_order(self, customer_name, customer_account):
        order = Order(customer_name, customer_account)
        self.orders.append(order)
        print(f"New order created for {customer_name}.")
        return order

    def show_open_orders(self):
        print("\n--- Open Orders ---")
        for order in self.orders:
            if not order.is_paid:
                print(f"- {order.customer_name}: €{order.get_total():.2f}")