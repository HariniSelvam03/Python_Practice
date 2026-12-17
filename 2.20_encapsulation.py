
class Bank:
    def __init__(self):
        self.__balance = 5000

    def show_balance(self):
        print("Account Balance:", self.__balance)

b = Bank()
b.show_balance()
