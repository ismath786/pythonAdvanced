#menu driven code
#1.write contenct in to file
#read content from a file
#3search a particular word in file
#4 append content to a file
#delete a file
#exit
def writecon():
    file_name=input("enter the file")
    f=open("file_name","w")
    content=input("enter the content")
    f.write(content)
    print("writing a content to a file is succcess")
def readcon():
    file_name=input("enter the file")
    f=open("file_name","r")
    s=f.read()
    print(s)
def search():
    file_name=input("enter the file name")
    word=input("enter the word")
    f = open("file_name", "r")
    s=f.read()
    if word in s:
        print("yes word found",word)
    else:
        print("not exist this word")
def append():
    file_name=input("enter the file name")
    f=open("file_name","a")
    new_content=input("enter the new content")
    f.write(new_content)
def delete():
    file_name=input("enter the file name")
    import os
    os.remove("file_name")
    print("file deleted")

while(1):
    print("1.write content in to file")
    print("2.Read a content from a file")
    print("3.Search a particular word in a file")
    print("4.Append content to a file")
    print("5.delete a file")
    ch=int(input("enter your choice"))
    if ch==1:
        writecon()
    elif ch==2:
        readcon()
    elif ch==3:
        search()
    elif ch==4:
        append()
    elif ch==5:
        delete()
    else:
        exit()