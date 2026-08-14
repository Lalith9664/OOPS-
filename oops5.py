from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
class creditcard(Payment):
    def pay(self,amount):
        print("Paid",amount,"using Credit Card")
class UPI(Payment):
    def pay(self,amount):
        print("Paid",amount,"using UPI")
class Cash(Payment):
    def pay(self,amount):
        print("Paid",amount,"using Cash")
payment=[creditcard(),UPI(),Cash()]
for p in payment:
    p.pay(1000)