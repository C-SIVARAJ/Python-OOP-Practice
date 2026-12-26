# PROPERTY DECORATOR IS USED TO CALL THE METHOD WITHOT USING PARENTHESIS (OR) USED TO CALL THE METHID AS AN ATTRIBUTE.
class Bank:
    def __init__(self,owner,balance):
        self.owner = owner
        self._balance = balance
    @property
    def Balance(self):
        return self._balance
    @Balance.setter
    def Balance (self,amount):
        if amount >0:
            self._balance = amount
        else:
            print("MINUS BALANCE SHOULDN'T BE MAINTAINED")
    @Balance.deleter
    def Balance(self):
        print('deleting the attribute Balance')
        del self._balance
acc = Bank('raju',30000)
print(acc.Balance)
acc.Balance = 20000
print(acc.Balance)
del acc.Balance


