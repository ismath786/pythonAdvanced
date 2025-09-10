class Vehicle:
    def __init__(self):
        self.brand=input("enter the brand")
        self.model=input("enter the model")
        self.color=input("enter the vehicle color")
        self.year=int(input("enter the year of the vehicle"))
    def show_details(self):
        print(self.brand,self.model,self.color,self.year)
class Car(Vehicle):
    def __init__(self):
        super().__init__()
        self.fuel_type=input("enter the fuel type:")
    def show_details(self):
        super().show_details()
        print(self.fuel_type)
class Bike(Vehicle):
    def __init__(self):
        super().__init__()
        self.cc=input("enter the cc of the bike:")
    def show_details(self):
        super().show_details()
        print(self.cc)
l=[]
while(1):
    print("1.Add Car details")
    print("2.Add Bike details")
    print("3.Show Vehicle details")
    print("4.Exit")
    ch=int(input("enter your choice"))
    if ch==1:
        c = Car()
        l.append(c)
    elif ch==2:
        b= Bike()
        l.append(b)
    elif ch==3:
        for i in l:
            i.show_details()
    else:
        exit()