class BankAccount:
    def __init__(self,acc_no,name,balance):
        self.acc_no=acc_no
        self.name=name
        self.__balance=balance
    #getter
    def get_balance(self):
        return self.__balance
    #setter
    def update_balance(self,amount):
        self.__balance+=amount

    def deposit(self,amount):
        if amount<=0:
            print("Enter positive amount")
        else:
            self.update_balance(amount)
            print("Amount Deposited")

    def withdraw(self,amount):
        if amount<0:
            print("Enter positive amount")
        elif amount>self.__balance:
            print("Insufficient balance")
        else:
            self.update_balance(-amount)
            print("Amount Withdrawn")
obj=BankAccount(123456,"Lalith",50000)
print(obj.get_balance())
obj.deposit(10000)
print(obj.get_balance())
obj.withdraw(1000)
print(obj.get_balance())
