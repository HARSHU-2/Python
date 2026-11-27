# getter setter methods
class BankAccount:

    def __init__(self):
        self.__balance = 0

    # Setter method
    def set_balance(self, balance):
        if balance > 0:
            self.__balance = balance
        else:
            print("Invalid Balance")

    # Getter method
    def get_balance(self):
        return self.__balance


b1 = BankAccount()

b1.set_balance(5000)

print("Balance:", b1.get_balance())
