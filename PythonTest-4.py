class Book:
    def _init_(self, title, author, is_borrowed=False):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed
    def borrow(self):
        if not self.is_borrowed:
             self.is_borrowed = True
             print("You have borrowed ", self.title,"by",self.author)
        else:
             print(f"Sorry, '{self.title}' is currently already borrowed.")
    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(f"Thank you for returning '{self.title}'.")
        else:
            print(f"'{self.title}' was not borrowed.")
    def check_status(self):
        status = "Borrowed"
        if self.is_borrowed:
            print("Not Available")
        else:
            print("Available")
book1 = Book("1984", "George Orwell")
book2 = Book("The Hobbit", "J.R.R. Tolkien")
book3 = Book("To Kill a Mockingbird", "Harper Lee")
book1.check_status()
book2.check_status()
book3.check_status()
print("-" * 40)
book1.return_book()
book3.return_book() 
print("-" * 40)
book1.check_status()
book2.check_status()
book3.check_status()
