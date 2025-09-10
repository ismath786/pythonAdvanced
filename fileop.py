##write a program to print the number of lines in a file
f=open("m.txt","r")
s=f.readlines()
print(len(s))
#write a program to print the number of words in a file
f=open("m.txt","r")
s=f.read()
y=s.split()
print(len(y))
#write program to print the last 5 lines from the file
f=open("m.txt","r")
s=f.readlines()
for i in range(-5,0):
    print(s[i])
#write a program to change the second line in a file
f=open("m.txt","r")
s=f.readlines()
s[1]="hello\n"
f=open("m.txt","w")
f.writelines(s)
#write a program to find the total number of digits,letters and spaces in a file
f=open("m.txt","r")
s=f.read()
count_n=0
count_l=0
count_s=0
for i in s:
    if i.isdigit():
        count_n +=1
    elif i.isalpha():
        count_l +=1
    elif i.isspace():
        count_s +=1
    else:
        pass
print("digits",count_n)
print("letters",count_l)
print("spaces",count_s)
#write a program to read from a text file and writes in to another file
f=open("m.txt","r")
s=f.read()
y=open("k.txt","w")
z=y.write(s)
