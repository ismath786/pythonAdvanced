#parent1: class name :hospital
#attributes: name,location,phone
#methods: show()
#parent2: Department class name
#attributes: dept_name,doctor_name
#methods: show()
#child : Patient
#attributes: patient_name,age,gender
#methods:show()
class Hospital:
    def __init__(self):
        self.name=input("enter the name of the hospital:")
        self.location=input("enter the location of the hospital:")
        self.phone=int(input("enter the phone number of the hospital"))
    def show_details(self):
        print("Name of the hospital:",self.name,"location of the hospital:",self.location,"phone number:",self.phone)
class Department:
    def __init__(self):
        self.dept_name=input("enter the department name:")
        self.doctor_name=input("enter the Doctor's name:")
    def show_details(self):
        print("department name:",self.dept_name,"Doctor's name:",self.doctor_name)
class Patient(Hospital,Department):
    def __init__(self):
        Hospital.__init__(self)
        Department.__init__(self)
        self.patient_name=input("enter the name of the patient:")
        self.age=int(input("enter the age of the patient"))
        self.gender=input("enter the gender of the patient")
    def show_details(self):
        Hospital.show_details(self)
        Department.show_details(self)
        print("Patients name:",self.patient_name,"patients age:",self.age,"patients gender",self.gender)
p=Patient()
p.show_details()
