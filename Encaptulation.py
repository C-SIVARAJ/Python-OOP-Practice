#Encaptulation in python
# a banking application scenario to understand the encaptulation
class Account:
    def __init__(self,balance):
        self.__balance = balance
    def deposit(self,amount):
        if 0 < amount:
            self.__balance += amount
            print("Deposit successful")
        else:
            print("unsuccessful")
    def WithDraw(self,amount):
        if 0<amount<=self.__balance:
            self.__balance -= amount
            print("withdrawl succesfull")
        else:
            print("insufficient balance")
    def get_balance(self):
        print(self.__balance)
acc = Account(2000)
acc.get_balance()
acc.deposit(40000)
acc.get_balance()
acc.WithDraw(500)
acc.get_balance()



