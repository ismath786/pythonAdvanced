#1.vehicle(parent class)
#attributes: brand,model year
#methods: show_details()
#Mileage (child class)
#attributes: mileage
# methods: show_details
class Vehicle:
    def __init__(self):
        self.brand=input("enter the Brand name")
        self.model=input("enter the model")
        self.year=int(input("enter the year"))
    def show_details(self):
        print(self.brand,self.model,self.year)
class Mileage(Vehicle):
    def __init__(self):
        super().__init__()
        self.mileage=int(input("enter the mileage"))
    def show_details(self):
        super().show_details()
        print(self.mileage)
m=Mileage()
m.show_details()
#2: create a Student class with name and roll number.
# Subclass is a Marklist that add mark in 3 subjects and add methods display_info() and calculate_total()
class Student:
    def __init__(self):
        self.name=input("enter the name of the student")
        self.rollnum=int(input("enter the rollnumber"))
    def show_details(self):
        print(self.name,self.rollnum)
class Marklist(Student):
    def __init__(self):
        super().__init__()
        self.sub1=int(input("enter the mark of sub1"))
        self.sub2 = int(input("enter the mark of sub2"))
        self.sub3 = int(input("enter the mark of sub3"))
    def display_info(self):
        super().show_details()
        print(self.sub1,self.sub2,self.sub3)
    def calculate_total(self):
        self.total=self.sub1+self.sub2+self.sub3
        print("the total mark of the student is",self.total)
s=Marklist()
s.display_info()
s.calculate_total()