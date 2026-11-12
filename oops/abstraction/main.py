# Abstraction is the procees of the hiding the implementation details and showing only the esential features of the object. 

# example : assume we are using the ATM machine for withdraw money we don't know how ATM machine will process our withdraw request but we know that we can withdrow money from ATM machine . 
from abc import ABC, abstractmethod 

print("program running ")

class Bank(ABC):  # this is the abstract class which is inherited from ABC class

    # @abstractmethod # this is the method decorator which is used to define the abstract method in the abstract class
    def pay(self,amt):
        pass

    def recipt(self):
        print("Recipt is generated")

class UPI(Bank):
    def __init__(self):
         pass
    def pay(self,amt):
        print("pay amt : ",amt)
    
obj1=UPI()
obj1.pay(250)