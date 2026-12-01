class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
class Car(Vehicle):
    def __init__(self, brand, model, fuel, seats):
        super().__init__(brand, model)
        self.fuel = fuel
        self.seats = seats
     def show(self):
        self.display()
        print("Fuel:", self.fuel)
        print("Seats:", self.seats)
class Bike(Vehicle):
    def __init__(self, brand, model, engine, mileage):
        super().__init__(brand, model)
        self.engine = engine
        self.milege = mileage
     def show(self):
        self.display()
        print("Engine:", self.engine)
        print("Mileage:", self.mileage)
c = Car("Hyundai", "i20", "Petrol", 5)
b = Bike("Honda", "Shine", "125cc", 55)

print("CAR DETAILS")
c.show()

print("BIKE DETAILS")
b.show()
