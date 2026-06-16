from abc import ABC, abstractmethod 

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
    
    @abstractmethod
    def receipt(self):
        pass

class Gpay(Payment):
    def pay(self):
        print("payment done by Gpay")

    def receipt(self):
        print("receipt of Gpay")

class CreditCard(Payment):
    def pay(self):
        print("payment done by creditcard")          

    def receipt(self):
        print("receipt of creditcard")

gpay = Gpay()
gpay.pay()
gpay.receipt()

creditcard = CreditCard()
creditcard.pay()
creditcard.receipt()


