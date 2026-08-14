class garage:
    def __init__(self,total_capacity,available_spots):
        self.__total_capacity=total_capacity
        self.available_spots=available_spots
        self.cars=[]
    def add_car(self):
        if self.available_spots>0:
            self.available_spots-=1
        else:
            print("no available spots")
    def remove_car(self):
        self.available_spots+=1
    def park_car(self,carname):
        if self.available_spots>0:
            self.cars.append(carname)
            self.available_spots-=1
            print(f'the car {carname} is added')
        else:
             print("no available spots")
    def display_available_spots(self):
        print(f'the available spots= {self.available_spots}')
garage1=garage(500,150)
garage1.display_available_spots()
garage1.add_car()
garage1.display_available_spots()
garage1.remove_car()
garage1.display_available_spots()
garage1.park_car('BMW')
garage1.display_available_spots()
        
        