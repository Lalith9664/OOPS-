class Vehicle:
    def __init__(self,brand,speed,fuel):
        self.brand=brand
        self.speed=speed
        self.fuel=fuel
class car(Vehicle):
    def __init__(self,brand,speed,fuel,no_of_doors):
        super().__init__(brand,speed,fuel)
        self.no_of_doors=no_of_doors
    def display_info(self):
        print("Brand",self.brand)
        print("Speed",self.speed)
        print("Fuel",self.fuel)
        print("No of Doors",self.no_of_doors)
class bike(Vehicle):
    def __init__(self,brand,speed,fuel,has_gear):
        super().__init__(brand,speed,fuel)
        self.has_gear=has_gear
    def display_info(self):
        print("Brand",self.brand)
        print("Speed",self.speed)
        print("Fuel",self.fuel)
        print("Has Gear",self.has_gear)
class truck(Vehicle):
    def __init__(self,brand,speed,fuel,loadcapacity):
        super().__init__(brand,speed,fuel)
        self.loadcapacity=loadcapacity
    def display_info(self):
        print("Brand",self.brand)
        print("Speed",self.speed)
        print("Fuel",self.fuel)
        print("Load Capacity",self.loadcapacity)
car=car("Toyota",200,"Petrol",4)
bike=bike("Honda",150,"Petrol",True)
truck=truck("Tata",120,"Diesel","5 Ton")
car.display_info()
print("===========================================")
bike.display_info()
print("===========================================")
truck.display_info()