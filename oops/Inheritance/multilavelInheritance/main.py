
class Bank:
    state = "UP"

    def __init__(self, name):
        self.name = name


class Branch(Bank):
    def __init__(self, name, code):
        super().__init__(name)
        self.code = code


class User(Branch):
    def __init__(self, name, code, accno):
        super().__init__(name, code)
        self.accno = accno

    def info(self):
        print("=" * 30)
        print("Bank Name:", self.name)
        print("Branch Code:", self.code)
        print("Account Number:", self.accno)
        print("State:", self.state)


# Create 10 users in a list
users = [
    User("SBI", "BR101", 1001),
    User("SBI", "BR102", 1002),
    User("PNB", "BR103", 1003),
    User("HDFC", "BR104", 1004),
    User("ICICI", "BR105", 1005),
    User("Axis", "BR106", 1006),
    User("BOB", "BR107", 1007),
    User("Canara", "BR108", 1008),
    User("Union", "BR109", 1009),
    User("IDBI", "BR110", 1010)
]

# Print all users
for user in users:
    user.info()
