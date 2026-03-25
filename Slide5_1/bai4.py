class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        
    def display_info(self):
        print(f"Phương tiện: {self.brand} {self.model} ({self.year})")

class Car(Vehicle):
    def __init__(self, brand, model, year, num_doors):
        super().__init__(brand, model, year)
        self.num_doors = num_doors
        
    def display_info(self):
        print(f"Ô tô: {self.brand} {self.model} ({self.year}) - {self.num_doors} cửa")

class Bike(Vehicle):
    def __init__(self, brand, model, year, bike_type):
        super().__init__(brand, model, year)
        self.bike_type = bike_type 
        
    def display_info(self):
        print(f"Xe đạp: {self.brand} {self.model} ({self.year}) - Loại: {self.bike_type}")

car = Car("Toyota", "Camry", 2024, 4)
bike = Bike("Giant", "Escape 3", 2023, "Road")

car.display_info()
bike.display_info()