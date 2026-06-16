class BankAccount:
    def __init__(self):
        self.__balance = 10000

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited {amount}. New balance: {self.__balance}")
    def withdraw(self, amount):
        if amount > self.__balance:
            print("insufficient amoount available")
        else:
            self.__balance -= amount
            print(f"withdraw {amount}. New balance: {self.__balance}")
    def get_balance(self):
        print(f"Current balance: {self.__balance}")


   
object1 = BankAccount()
object1.deposit(5000)
object1.withdraw(2000)
object1.get_balance()

object2 = BankAccount()
object2.deposit(3000)
object2.withdraw(4000)
object2.get_balance()        

