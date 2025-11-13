
class Vehicle:
    def accelerate(self):
        raise NotImplementedError("Subclass must implement abstract method")

    def brake(self):
        raise NotImplementedError("Subclass must implement abstract method")

class Motorcycle(Vehicle):
    def accelerate(self):
        return "Motorcycle accelerates fast"

    def brake(self):
        return "Motorcycle stops quickly"

class Bus(Vehicle):
    def accelerate(self):
        return "Bus is accelerating slowly"

    def brake(self):
        return "Bus brakes carefully."

vehicles = [Motorcycle(), Bus()]

for v in vehicles:
    print(v.accelerate())
    print(v.brake())
