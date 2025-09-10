# class Parent:
#     def f1(self):
#         print("f1 method")
#     def f2(self):
#         print("f2 method")
# class Child(Parent):
#     def f2(self):
#         super().f2()
#         print("in child class")
#     def f3(self):
#         print("f3 method")
# c=Child()
# c.f1()
# c.f2()
# c.f3()
class Person:
    def __init__(self):
        self.name=input("enter the name")
        self.age=int(input("enter the age"))
        self.gender=input("enter the gender M/F")
    def show_details(self):
        print(self.name,self.age,self.gender)
class Employee(Person):
    def __init__(self):
        super().__init__()
        self.empid=int(input("enter the employee ID"))
        self.salary=int(input("enter the salary"))
    def show_details(self):
        super().show_details()
        print(self.empid,self.salary)
    def annual_income(self):
        print("the annual income of the employee",self.salary*12)
e1=Employee()
e1.show_details()
e1.annual_income()