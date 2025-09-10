class Employee:
    def __init__(self):
        self.id=int(input("enter the emp_id"))
        self.name=input("enter the emp name")
        self.desig=input("enter the emp designation")
        self.salary=int(input("enter the salary"))
        self.place=input("enter the place")
        self.gender=input("enter the gender M/F")
    def show_details(self):
        print("employee Id",self.id,"Name",self.name,"designation",self.desig,"Salary",self.salary,"Place",self.place,"Gender",self.gender)
p1=Employee()
# p2=Employee()
p1.show_details()
# p2.show_details()