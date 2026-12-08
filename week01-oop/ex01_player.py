class Player:
    def __init__(self, name, position):
        self.name = name 
        self.position = position
        self.goals = 0
        

    def score_goal(self):
        self.goals += 1
   


class Goalkeeper(Player):
    def __init__(self, name):
        super().__init__(name, "Goalkeeper")
        self.save = 0

    def save_goal(self):
            self.save += 1
        
         


if __name__ == "__main__":
        p = Player("badr", "striker") 
        p.score_goal()
        print(p.name, "has", p.goals, "goals")

        gk = Goalkeeper("Bounou")
        gk.save_goal()
        print(gk.name, "save", gk.save, "goals")