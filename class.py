class Animal:
    
    def __init__(self,name,colour,size,no_of_legs):
        self.name = name
        self.colour = colour
        self.size = size
        self.no_of_legs = no_of_legs
        
    def description(self):
        print(f"The name of the animals is {self.name}, it is {self.colour}, it has {self.no_of_legs} legs, and it is about {self.size} in size.")

goat = Animal(name="Goat", colour="Black", size= "10kg", no_of_legs=4)
print(goat.description())



#Inheritance

class Dog(Animal):
    pass

my_dog = Dog(name="Leo", colour="Brown", size= "10kg", no_of_legs=4)

print(my_dog.name)
print(my_dog.description())