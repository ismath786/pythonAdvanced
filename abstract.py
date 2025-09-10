#abc-built in module
#ABC-abstarct Base Class
#
from abc import ABC,abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    @abstractmethod
    def accelerate(self):
        pass

    @abstractmethod
    def apply_brake(self):
        pass
class Car(Vehicle):
    def start(self):
        print("start in car")
    def stop(self):
        print("stop in car")
    def accelerate(self):
        print("accelerate in car")
    def apply_brake(self):
        print("apply brake in car")
c=Car()
class Truck(Vehicle):
    def start(self):
        print("start in truck")
    def stop(self):
        print("stop in truck")
    def accelerate(self):
        print("accelerate in truck")
    def apply_brake(self):
        print("apply brake in truck")
t=Truck()