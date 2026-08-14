#Food Delivery System
from abc import ABC,abstractmethod
class User:
    def __init__(self,name,email,phone_no):
        self.name=name
        self.email=email
        self.phone_no=phone_no
class Customer(User):
    def __init__(self,name,email,phone_no,address):
        self.__name=name
        self.__email=email
        self.__phone_no=phone_no
        self.__address=address
    def getuserinfo(self):
        print("name",self.__name)
        print("email",self.__email)
        print("Phone_no",self.__phone_no)
        print("Address",self.__address)
class Delivery_partner(User):
    def __init__(self,name,email,phone_no,salary):
        self.__name=name
        self.__email=email
        self.__phone_no=phone_no
        self.__salary=salary
        print("name",self.__name)
        print("email",self.__email)
        print("Phone_no",self.__phone_no)
        print("salary",self.__salary)
    def getuserinfo(self):
        print("name",self.__name)
        print("email",self.__email)
        print("Phone_no",self.__phone_no)
        print("salary",self.__salary)
class Payment(ABC):
    @abstractmethod
    def pay(self):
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
