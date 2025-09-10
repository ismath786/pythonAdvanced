#
# #1.define a class named Circle with attribute radius and getarea() and getperimeter()
# #create two objects c1 and c2.print area and perimeter of each circle object
# class Circle:
#     def __init__(self):
#         self.radius=int(input("enter the radius"))
#     def getarea(self):
#         area=3.14*self.radius**2
#         print("the area of the circle is:",area)
#     def getperimeter(self):
#         perimeter=2*3.14*self.radius
#         print("the perimeter of the circle is:",perimeter)
# c1=Circle()
# c1.getarea()
# c1.getperimeter()
# c2=Circle()
# c2.getarea()
# c2.getperimeter()
#
# #2.define a class named Account with attributes
# # acctnumber,acctname,balance and methods withdraw() deposit() and showbalance().
# # create two account objects and call each method
# class Account:
#     def __init__(self):
#         self.acctnumber=int(input("enter the account number"))
#         self.acctname=input("enter the account name")
#         self.balance=int(input("enter the balance"))
#     def withdraw(self):
#         amount=int(input("enter the amount"))
#         self.balance=self.balance-amount
#         # print("after the withrawal the balance amount is",self.balance)
#     def deposit(self):
#         amount=int(input("enter the amount to deposit"))
#         self.balance=self.balance+amount
#         # print("after the deposit of the amount the balance is",self.balance)
#     def show_balance(self):
#         print("the total balance amount is",self.balance)
# a1=Account()
# a2=Account()
# # a1.withdraw()
# # a1.deposit()
# # a1.show_balance()
# # a2=Account()
# # a2.withdraw()
# # a2.deposit()
# # a2.show_balance()
# l=[a1,a2]
# for i in l:
#     print(i.acctnumber,i.acctname,i.balance)
#     i.withdraw()
#     i.deposit()
#     i.show_balance()
#menu driven code
#1.create Account
#2.withdraw
#3.deposit
#4.show balance

class Account:
    def __init__(self):
        self.acctnumber=int(input("enter the account number"))
        self.acctname = input("enter the account name")
        self.balance = int(input("enter the balance"))
    def withdraw(self):
        amount=int(input("enter the amount"))
        self.balance=self.balance-amount
    def deposit(self):
        amount = int(input("enter the amount"))
        self.balance = self.balance+amount
    def show_balance(self):
        print("the account no",self.acctnumber,"the account name:",self.acctname,"balance is:",self.balance)
l=[]
while(1):
    print("1.create account")
    print("2.withdraw")
    print("3.deposit")
    print("4.show balance")
    ch=int(input("enter your choice"))
    if ch==1:
        a=Account()
        l.append(a)
        for i in l:
            print(i.acctnumber,i.acctname,i.balance)
    elif ch==2:
        number=int(input("enter the account number"))
        for i in l:
            if i.acctnumber == number:
                i.withdraw()
                break
            else:
                print("invalid")
    elif ch==3:
        number=int(input("enter the account number"))
        for i in l:
            if i.acctnumber==number:
                i.deposit()
                break
            else:
                print("invalid")

    elif ch==4:
        number=int(input("enter the account number"))
        for i in l:
            if i.acctnumber==number:
                i.show_balance()
                break
            else:
                print("invalid")
    else:
        exit()