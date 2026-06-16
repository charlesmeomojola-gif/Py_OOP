class Car():
    
    def __init__(self,name,brand,no_of_tyres):
        self.name = name
        self.brand = brand
        self.no_of_tyres = no_of_tyres
        
    def accelerate(self):
        print(f"{self.name} is accelerating..........")
        
ferrari = Car(name="Ferrari", brand="Mobile Car", no_of_tyres=4)
ferrari2 = Car(name="Samuel's Ferrari", brand="Mobile Car", no_of_tyres=6)

print(ferrari.no_of_tyres)
print(ferrari2.accelerate())
    