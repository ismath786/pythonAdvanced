# #nedd to ask for numbers after showing the error
# while(1):
#     try:
#         n = int(input("enter the number"))
#         import math
#         result = math.factorial(n)
#         print(result)
#     except ValueError:
#         print("ValueError occurs")
#     else:
#         exit()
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
# import re
# s="""John is 18 and Sam is 40
#      Mike is 60 and Joseph is 45"""
# names=re.findall('[A-Z][a-z]+',s)
# print(names)
# ages=re.findall('[0-9]{2}',s)
# print(ages)
# import re
# s="abd abcd abccd abcccd abed"
# r=re.findall("abc*d",s)
# print(r)
# s="abd abcd abccd abcccd abed"
# r=re.findall("abc+d",s)
# print(r)
# s="abd abcd abccd abcccd abed"
# r=re.findall("abc?d",s)
# print(r)
# s="abd abcd abccd abcccd abed"
# r=re.findall("abc{1,3}d",s)
# print(r)
# s="abd abcd abccd abcccd abed"
# r=re.findall("abc{2}d",s)
# print(r)
# s="sam mike john alen jose"
# #find all words starting with j
# import re
# r=re.findall('[j][a-z]+',s)
# print(r)
# 1.Find all words starting with s,p,r
s="mat pat cat rat sat bat"
import re
r=re.findall('[spr]at',s)
print(r)
# #2.Find all words starting with except s,p,or r and ens at 'at
# s="mat pat cat rat bat"
# import re
# r=re.findall('[^spr]at',s)
# print(r)
# #3.Find all 3,4,5 letter words from the string
# b="python is a programming language gjh hhjj jbjbj"
# import re
# r=re.findall(r'\b[a-z]{3,5}\b',b)
# print(r)
# #4.Find all 3 digit/4digit/5digit numbers from the string
# y="123 577782 4356 988757373 84526"
# import re
# r=re.findall(r'\b[0-9]{3,5}\b',y)
# print(r)
# k="hello world hello_python !hello!world hellohello world"
# import re
# # r=re.findall(r'\bhello\b',k)
# # print(r)
# s="hello world"
# import re
# m=re.match(r'hello',s)
# if(m):
#     print("Match Found")
#     print(m.group())
# else:
#     print("No Match")
# k="hi python hello python"
# import re
# m=re.search(r'\bh[a-z]+\b',k)
# if(m):
#     print("match found")
#     print(m.group())
# else:
#     print("No match")
# s="hello world"
# import re
# m=re.match(r'hello',s)
# if(m):
#     print("Match Found")
#     print(m.group())
# else:
#     print("No Match")
# k="hi python hello python"
# import re
# m=re.findall(r'\bh[a-z]+\b',k)
# if(m):
#     print("match found")
#     print(m)
# else:
#     print("No match")
# s="john@abc.com and mike@pqr.com"
# import re
# r=re.sub(r'@[a-z]+','@gmail',s)
# print(r)
# s="python is a programming language"
# import re
# y=re.split(r'\s',s)
# print(y)
#Q1.Find all words starting with s,p or r and ends at 'at
s="sat mat pat cat rat bat"
import re
r=re.findall(r'[spr]at',s)
print(r)

