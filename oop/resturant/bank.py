class BankAccount:
    def __init__(self, owner_name, pin):
        self.__owner = owner_name
        self.__pin = pin
        self.__balance = 0.0

    # setter method
    def deposit(self, amount):
        if amount <= 0:
            raise Exception("invaild deposit amount")

        pin = input("enter your pin: ")
        if pin == self.__pin:
            self.__balance += amount
            print(f"Deposited ${amount:.2f}")
        else:
            raise Exception("incorret pin")
   
   
    #getter method
    def get_balance(self, entered_pin):
        if entered_pin == self.__pin:
            return self.__balance
        else:
            print("Wrong PIN! No peeking!")
            return None

    def withdraw(self, amount):
        if amount <= 0:
            print("invaild withdraw amount")
        pin = input("enter your pin: ")

        if pin == self.__pin:
            if amount > self.__balance:
                raise Exception("insufficient balance")
            self.__balance -= amount
            print(f"{amount} deducted from account:")
        else:
            raise Exception("incorret pin")

# ---- Set up a b = ank ----
# my_bank = BankAccount("Alex", "1234")
# my_bank.deposit(10.00)
# my_bank.deposit(5.50)
# my_bank.withdraw(3.00)

# print("\n--- Let's try to sneak a look at the balance ---\n")
