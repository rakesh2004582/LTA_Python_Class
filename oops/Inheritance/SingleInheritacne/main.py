class Animal:
     place = "Earth"
     def __init__(self,name):
          self.name=name
     def create(self):
          print("Animal Created")

     def speak(self):
          print(f"{self.name} is speaking")

class Dog(Animal):
     def __init__(self, name,breed):
          self.place=super().place
          self.breed=breed
          super().__init__(name)
          super().create()
     def info(self):
          print("="*30)
          print(self.name)
          print(self.place)
          print(self.breed)
        
     

dog=Dog("ABC","XYZ")
dog.info()
# dog.speak()
# dog.create()
