'''
Create BankAccount class with attributes account_no and balance:
Add methods:
    1. deposit( amount )
    2. withdraw( amount)
    3. display_balance()

'''

class Account:

    def __init__(self, acc, bal):
        
        self.acc = acc
        self.bal = bal
        
    def deposit( self, amt):
        self.bal = self.bal + amt
        
    def withdraw( self, amt ):
        self.bal = self.bal - amt
        
    def display( self ):
        print("Acc Number: ", self.acc )
        print("Bal: ", self.bal )



b1 = Account( 101, 5000 )

b1.deposit( 500 )
b1.withdraw( 1500 )

b1.display( )