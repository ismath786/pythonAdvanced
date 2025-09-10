# class Person:
#     def __init__(self,n,a):
#         self.name=n
#         self.age=a
#     def show_details(self):
#         print(self.name,self.age)
# p1=Person('Arun',23)
# p2=Person('Anu',24)
# p1.show_details()
# p2.show_details()
# #dynamic
# class Person:
#     def __init__(self):
#         self.name=input("enter the name")
#         self.age=int(input("enter the age"))
#     def show_details(self):
#         print(self.name,self.age)
# p1=Person()
# p2=Person()
# p1.show_details()
# p2.show_details()
from symtable import Class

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



