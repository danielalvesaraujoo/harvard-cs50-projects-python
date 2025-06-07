class hat:
    def __init__(self):
        self.houses = ["Gryffindor","Hufflepuff", "Ravenclaw", "Slytherin"]

    def sort(self, name):
        print(name, "is in", ramdom.choice(self.houses))


hat = Hat()
hat.sort("Harry")
