class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print(f"🚗 {self.brand} vehicle is starting.")

    def display_info(self):
        print(f"   [Vehicle Info] Brand: {self.brand}")


class ElectricVehicle:
    def __init__(self, brand, battery_capacity):
        self.brand = brand
        self.battery_capacity = battery_capacity

    def charge(self):
        print(f"⚡ {self.brand} electric vehicle is charging with a {self.battery_capacity} kWh battery.")

    def display_info(self):
        print(f"   [EV Info] Brand: {self.brand}, Battery: {self.battery_capacity} kWh")


class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def start(self):
        print(f"🚗💨 {self.brand} {self.model} car is starting.")

    def display_info(self):
        print(f"   [Car Info] Brand: {self.brand}, Model: {self.model}")


class Bike(Vehicle):
    def __init__(self, brand, bike_type):
        super().__init__(brand)
        self.type = bike_type

    def start(self):
        print(f"🏍️ {self.brand} {self.type} bike is starting.")

    def display_info(self):
        print(f"   [Bike Info] Brand: {self.brand}, Type: {self.type}")


class Evbike(Bike, ElectricVehicle):
    def __init__(self, brand, bike_type, battery_capacity):
        # Explicitly initialize parents for multiple inheritance
        Bike.__init__(self, brand, bike_type)
        ElectricVehicle.__init__(self, brand, battery_capacity)

    def start(self):
        print(f"⚡🏍️ {self.brand} {self.type} electric bike is starting.")

    def charge(self):
        ElectricVehicle.charge(self)

    def display_info(self):
        print(f"   [EV-Bike Info] Brand: {self.brand}, Type: {self.type}, Battery: {self.battery_capacity} kWh")


# ==========================================
# Demonstration / Driver Code
# ==========================================
if __name__ == "__main__":
    print("--- Testing Vehicle Hierarchies ---")
    
    # 1. Base Vehicle
    v = Vehicle("GenericBrand")
    v.start()
    v.display_info()
    print()

    # 2. Car
    car = Car("Toyota", "Camry")
    car.start()
    car.display_info()
    print()

    # 3. Bike
    bike = Bike("Yamaha", "Sport")
    bike.start()
    bike.display_info()
    print()

    # 4. Standalone Electric Vehicle
    ev = ElectricVehicle("Tesla", 75)
    ev.charge()
    ev.display_info()
    print()

    # 5. Electric Bike (Multiple Inheritance)
    ev_bike = Evbike("Zero", "Cruiser", 14.4)
    ev_bike.start()
    ev_bike.charge()
    ev_bike.display_info()
    
    # Check Method Resolution Order (MRO) for Evbike
    print(f"\nEvbike MRO: {[cls.__name__ for cls in Evbike.__mro__]}")