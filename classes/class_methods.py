# Example 3: Instance methods

class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def start_engine(self):
        return f"{self.brand} engine started."

car1 = Car("Toyota", 2022)
print(car1.start_engine())
