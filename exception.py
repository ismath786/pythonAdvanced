# try:
#     n1=int(input("enter the number"))
#     n2=int(input("enter the number"))
#     q=n1/n2
#     print("result",q)
# except:
#     print("error occurs")
# else:
#     pass
# try:
#     n1=int(input("enter the number"))
#     n2=int(input("enter the number"))
#     q=n1/n2
#     print("result",q)
# except ValueError:
#     print("Valueerror occurs")
# except ZeroDivisionError:
#     print("ZeroDivisonerror occurs")
# except:
#     print("error occurs")
# else:
#     pass
# n=int(input("enter the number"))
# import math
# result=math.factorial(n)
# print(result)
#use exception handling code to handle value error exception
# try:
#     n = int(input("enter the number"))
#     import math
#
#     result = math.factorial(n)
#     print(result)
# except ValueError:
#     print("ValueError occurs")
# else:
#     pass
#
#
#
#
# #f=open("k.txt","r")
# #s=f.read()
# #print(s)
# #use exception handling block to handle FileNotFoundError Exception
# try:
#     f = open("c.txt", "r")
#     s = f.read()
#     print(s)
# except FileNotFoundError:
#     print("FileNotFoundError occurs")
# else:
#     pass
#nedd to ask for numbers after showing the error
while(1):
    try:
        n = int(input("enter the number"))
        import math
        result = math.factorial(n)
        print(result)
    except ValueError:
        print("ValueError occurs")
    else:
        pass
# def f():
#     try:
#         n=int(input("enter the number"))
#         import math
#         result=math.factorial(n)
#         print(result)
#     except ValueError:
#         print("value error")
#         f()
#     else:
#         pass
# def f():
#     try:
#         n=int(input("enter the number"))
#         import math
#         result=math.factorial(n)
#         print(result)
#     except ValueError as m:
#         print(m)
#         f()
#     else:
#         pass



