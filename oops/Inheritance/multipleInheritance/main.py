
class Batter:
    def __init__(self, name, team):
        self.name = name
        self.team = team

    def bat(self):
        print(f"{self.name} from {self.team} is batting.")


class Bowler:
    def __init__(self, name, team):
        self.name = name
        self.team = team

    def bowl(self):
        print(f"{self.name} from {self.team} is bowling.")


class AllRounder(Batter, Bowler):
    def __init__(self, name, team):
        Batter.__init__(self, name, team)
        Bowler.__init__(self, name, team)

    def info(self):
        print("=" * 35)
        print("Name:", self.name)
        print("Team:", self.team)
        self.bat()
        self.bowl()


# Create 10 AllRounder objects
players = [
    AllRounder("Hardik Pandya", "India"),
    AllRounder("Ravindra Jadeja", "India"),
    AllRounder("Ben Stokes", "England"),
    AllRounder("Shakib Al Hasan", "Bangladesh"),
    AllRounder("Glenn Maxwell", "Australia"),
    AllRounder("Mitchell Marsh", "Australia"),
    AllRounder("Andre Russell", "West Indies"),
    AllRounder("Sam Curran", "England"),
    AllRounder("Cameron Green", "Australia"),
    AllRounder("Sikandar Raza", "Zimbabwe")
]

# Print all players
for player in players:
    player.info()
