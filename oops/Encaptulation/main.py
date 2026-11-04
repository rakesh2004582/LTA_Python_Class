# Encaptulatin in python is machnism where we bind the data and the methods in to a single Unit called encapsulation. 

# we can define the data member as private by the using the dubble underscore(__) so that can only be access in side the class. when we want to access the private data member we can use the getter and setter methods.

# we can also define the data member as protected by using the single underscore(_) so that can be access in the subclass but not outside the class.

#@property decorator is used to define the getter method for the private data member . we can also use the @property decorator to define the setter method for the private data member. 
#exmaple of gatter and setter method using the @property decorator 
class Bank:
    def __init__(self, name, account_number):
        self.__name = name
        self.__account_number = account_number
    @property
    def name(self): # this is the getter method for the private data member __name
        return self.__name
    @name.setter
    def name(self, name):# this is the setter method for the private data member __name
        if len(name)<=3:
            raise Exception("Your name is not valid . please check")
        self.__name = name

#




class State:
    def __init__(self, name, capital, population):
        self.name = name                 # Public: Can be accessed anywhere
        self._capital = capital         # Protected: Intended for this class and subclasses
        self.__population = population   # Private: Restricted strictly to this class
        
    def display(self):
        print("==" * 15)
        print(f"State/UT Name: {self.name}")
        print(f"Capital: {self._capital}")
        print(f"Population: {self.__population}")

    @property
    def population(self):
        return self.__population

    @population.setter
    def population(self, population):
        if population < 0:
            print("Population cannot be negative")
        else: 
            self.__population = population

# --- USE CASE: SUBCLASSING (INHERITANCE) ---
# UnionTerritory inherits from State and can directly use the protected '_capital' member
class UnionTerritory(State):
    def __init__(self, name, capital, population, administrator):
        # Call the parent class constructor
        super().__init__(name, capital, population)
        self.administrator = administrator

    def display_ut_details(self):
        # Good Practice: Subclasses can legitimately access protected members (_capital)
        print(f"UT: {self.name} | Capital: {self._capital} | Administered by: {self.administrator}")


# --- Executing the Code ---

# 1. Working with State Objects
up = State("Uttar Pradesh", "Lucknow", 200000000)
up.name = "UP"

# Bad Practice: Modifying a protected member directly from outside the class.
# Python allows it, but it violates the encapsulation rule because '_capital' is internal.
up._capital = "Kasganj" 

up.population = -20  # Prints validation error, retains old population value
up.display()

# 2. Demonstrating the Proper Use Case via Inherited Subclass
delhi = UnionTerritory("Delhi", "New Delhi", 19000000, "Lieutenant Governor")
delhi.display_ut_details()  # Accesses _capital internally through the child class method
