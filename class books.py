class Books:
    def __init__(self):
        self.book_no=int(input("enter the book_id"))
        self.title=input("enter the title")
        self.author=input("enter the author")
        self.price=int(input("enter the price"))
    def show_book_no(self):
        print(self.book_no)
    def set_book_no(self):
        self.book_no=int(input("enter the new book_no"))
        print(self.book_no)
    def show_title(self):
        print(self.title)
    def set_title(self):
        self.title=input("enter the new title")
        # print(self.title)
        self.show_title()

    def show_author(self):
        print(self.author)

    def set_author(self):
        self.author = input("enter the new author")
        # print(self.author)
        self.show_author()

    def show_price(self):
        print(self.price)

    def set_price(self):
        self.price = int(input("enter the new price"))
        # print(self.price)
        self.show_price()
b1=Books()
b1.show_book_no()
b1.show_title()
b1.show_author()
b1.show_price()
b1.set_book_no()
b1.set_title()
b1.set_author()
b1.set_price()