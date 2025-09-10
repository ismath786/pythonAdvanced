#Task 7
##1.write a program to reverse the lines in a file
f=open("k.txt","r")
l=f.readlines()
l.reverse()
f=open("k.txt","w+")
f.writelines(l)
f.seek(0,0)
s=f.read()
print(s)

#2.Given a string
s="Moblile numbers are 9867354671 and 6776377881"
#write a prpgram to extract mobile numbers.
import re
r=re.findall(r'\d+',s)
print(r)
#3.write aprogram to chcek whether the entered number is a valid mobile number
s="Moblile numbers are 9867354671 and 6776377881"
import re
m=re.findall(r'\b^[6789]\d{9}$\b', s)
if(m):
    print("Valid")
    print(m.group())
else:
    print("Invalid")
#4.create a class category with attributes categorynam and method display(),
# and create subclass Product with attributes productname,price,quantity,description and methods display() and totalprice()
class Category:
    def __init__(self):
        self.categoryname=input("enter the name:")
    def display(self):
        print(self.categoryname)
class Product(Category):
    def __init__(self):
        super().__init__()
        self.productname=input("enter the product name")
        self.price=int(input("enter the price"))
        self.quantity=int(input("enter the quantity"))
        self.description=input("enter the description")
    def display(self):
        super().display()
        totalprice=self.quantity*self.price
        print("product name is",self.productname,"price of item",self.price,"the quantity:",self.quantity,"description:",self.description,"price is:",totalprice)

p=Product()
p.display()
#5.given a list=['10','20','abc','30']
#convert each element in to int type.If an exception occurs handle with try-except handling block.

l=["10","20","abc","30"]
new_list=[]
for i in l:
    try:
        new_list.append(int(i))
    except(ValueError):
        print(i,"cant convert in to integer!!!")
print(new_list)



