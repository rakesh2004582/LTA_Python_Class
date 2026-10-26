class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"
    
class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)
    def speak(self):
        return "Woof!"
    
class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        return "Meow!"

# Create instances of Dog and Cat
dog = Animal("Buddy")
cat = Cat("Whiskers")
dog1 = Dog("Buddy")
print(dog1.speak())  # Output: Woof!

print(dog.speak())  # Output: Some sound
print(cat.speak())  # Output: Meow!