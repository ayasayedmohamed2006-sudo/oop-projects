
class car:
    def __init__(self,name):
        self.name=name
    def drive(self):
        print("driving the car")
    def show_info(self):
        print( f"the car's name is {self.name}")
class battery:
    
    def charge(self):
        print(" Battery is charging")
    def check_range(self,charge):
        if charge >=0 and charge<=100:
            print(f"the remaining charge is {charge}")
        else:
            print("somthing is wrong")  
class electric_car(car,battery):
    pass
car1=electric_car("bmw")
car1.drive()
car1.show_info()
car1.charge()
car1.check_range(40)
        
        
        