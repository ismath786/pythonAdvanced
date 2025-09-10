#menu driven code
#1.add book
#2.booklist
#3.book details
#4.update book
#5.delete book
#attributes book_id,title,author,price
#methods
#show_deatils(),updatebook(),deletebook()
class Books:
    def __init__(self):
        self.book_no = int(input("enter the book_id"))
        self.title = input("enter the title")
        self.author = input("enter the author")
        self.price = int(input("enter the price"))
    def show_details(self):
        print(self.book_no,self.title,self.author,self.price)
    def updatebook(self):
        self.title=input("enter the new title")
        self.author=input("enter the new author's name")
        self.price=input("enter the new price")
    def deletebook(self):
        l.remove(self)
        print("the book with this:",self.book_no,"is deleted")

l=[]
while(1):
    print("1.Addbook")
    print("2.Booklist")
    print("3.Book Details")
    print("4.Update Book")
    print("5.Delete Book")
    ch=int(input("enter your choice:"))
    if ch==1:
        a=Books()
        l.append(a)
        for i in l:
            print(i.book_no,i.title,i.author,i.price)
            print("book added sucessfully")
    elif ch==2:
        for i in l:
            i.show_details()
    elif ch==3:
        number=int(input("enter the book_no"))
        for i in l:
            if(i.book_no==number):
                i.show_details()
                break
            else:
                print("book with this ID not exist")
    elif ch==4:
        number=int(input("enter the book_no"))
        for i in l:
            if(i.book_no==number):
                i.updatebook()
                break
            else:
                print("book with this ID not exist")
    elif ch==5:
        number=int(input("enter the book_no"))
        for i in l:
            if(i.book_no==number):
                i.deletebook()
                break
            else:
                print("book with this ID not exist")
    else:
        exit()
