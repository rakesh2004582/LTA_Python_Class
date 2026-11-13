# 1. Single Inheritance: Create a parent class Animal with an eat() method. Create a child class Dog with a bark() method.

class Animal:
    def eat(self):
        print("Animal is eating.")
class Dog(Animal):
    def bark(self):
        print("Dog is barking.")