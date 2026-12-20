
class PiggyBank:
    def __init__(self, owner_name, pin):
        self.__owner = owner_name
        self.__pin = pin
        self.__balance = 0.0

    # setter method
    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited ${amount:.2f}")

    #getter method
    def get_balance(self, entered_pin):
        if entered_pin == self.__pin:
            return self.__balance
        else:
            print("Wrong PIN! No peeking!")
            return None


# ---- Set up a bank ----
my_bank = PiggyBank("Alex", "1234")
my_bank.deposit(10.00)
my_bank.deposit(5.50)

print("\n--- Let's try to sneak a look at the balance ---\n")

# The RIGHT way — using the getter method
# print("Trying the RIGHT way (using get_balance)...")
# balance = my_bank.get_balance("1234")
# print(f"  Balance: ${balance:.2f}")

# print()

# # The SNEAKY way — accessing the private attribute directly
print("Trying the SNEAKY way (going straight for __balance)...")
# print("Get ready for an error!\n")

# print(my_bank.__balance)

# Task:
"""
Add a __max_balance private attribute.
#    Make it so you can't deposit more than the max.
#    Add a get_max_balance() getter so people can read it.
#    update the deposit function to only allow amount less than or equal to the max balance to be deposited.
"""
