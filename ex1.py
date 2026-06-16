class Animal:
    
    name = "Goat"
    kingdom = "Mammal"
    
animal_1 = Animal.name

print(f'The animal name is: {Animal.name}')

Animal.name = "Cow"

print(f'The animal name is: {Animal.name}')