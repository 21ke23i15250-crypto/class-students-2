class Parrot:
        def __init__(self , name, color):
              self.name = name 
              self.color = color

        def sing(self):
            print(f"{self.name} is singing and my color is {self.color}")

        def dance(self):
            print(f"{self.name} is dancing and my color is {self.color}")

Parrot1 = Parrot("Buddy" , "Green")
Parrot1.sing()
Parrot1.dance()

Parrot2 = Parrot("clichy" , "blue")
Parrot2.sing()
Parrot2.dance()
