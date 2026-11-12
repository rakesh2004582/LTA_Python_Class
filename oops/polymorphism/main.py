# polymorphism is a oops programing concept that allows us to define methods in the child class with the same name as defined in their parent class.  it is mainaly used for the purpose of the method overriding . 
# example A bank have the all methods like (withdrow ,deposit , check balance..etc) but we can use thease methods From ATM mchine and Online Banking system like UPI. so we can say that the methods are same but the implementation is different in both the cases.

mybalance = 1000
class Form:
    def __init__(self, name, account_number):
        self.name = name
        self.account_number = account_number

class Bank:
    def __init__(self, form):
        self.form = form
    def display(self):
        print(f"Name: {self.form.name}")
        print(f"Account Number: {self.form.account_number}")
        
    def withdraw(self,balance):
        global mybalance
        mybalance-=balance
        print(f"your withdroable amt {balance} and your remains balance is {mybalance}")

    def deposit(self):
        print("Deposit in Bank")

    def check_balance(self):
        print("Check balance in Bank")

class ATM(Bank):

    def withdraw(self,balance,pin):
        print("Withdraw from ATM")

    def deposit(self):
        print("Deposit in ATM")

    def check_balance(self):
        print("Check balance in ATM")
class UPI(Bank):
    def withdraw(self):
        print("Withdraw from UPI")

    def deposit(self):
        print("Deposit in UPI")

    def check_balance(self):
        print("Check balance in UPI")


user1 = Form("John Doe", "123456789")
bank = Bank(user1)
bank.display()
bank.withdraw(1000)