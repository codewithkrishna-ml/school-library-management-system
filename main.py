#PROJECT-SCHOOL LIBRARY MANAGEMENT SYSTEM
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_issued = False

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        if not self.books:
            print("The library is currently empty")
            return
        for book in self.books:
            if book.is_issued == True:
                status = "Not available"
            else:
                status = "available"
            
            print(f"Title:{book.title} | Author: {book.author} | Status: {status}")

    def issue_book(self, title):
        found = False
        for book in self.books:
            
            if book.title == title:
                found = True
                if book.is_issued == False:
                    book.is_issued = True
                    print(f"success: '{title}' has been issued successfully")
                else:
                    print(f"Error: '{title}' is already issued")
                break 
                
        
        if found == False:
            print(f"Error: '{title}' not found in the library")


my_library = Library()

b1 = Book("Python basic", "harry")
b2 = Book("Data structure", "Love Babber")

my_library.add_book(b1)
my_library.add_book(b2)

print("---------Initial Library status-----------")
my_library.display_books()

print("\n-------Issuing 'Python basic'---------")
my_library.issue_book("Python basic")

print("\n-----------Library Status after After Issuing--------")
my_library.display_books()

print("\n------Testing Error Cases--------")
my_library.issue_book("Python basic")
my_library.issue_book("java programming")
