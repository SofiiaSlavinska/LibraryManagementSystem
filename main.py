class Book:
    def __init__(self, title, author, year, genre, quantity):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.quantity = quantity
        self.available = quantity

    def show_info(self):
        print(f"Title: {self.title}"
              f"\nAuthor: {self.author}"
              f"\nYear: {self.year}"
              f"\nGenre: {self.genre}"
              f"\nQuantity: {self.quantity}"
              f"\nAvailable: {self.available}")

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.borrowed_books = []

class Library:
    def __init__(self):
        self.books = {}
        self.users = {}

    def login(self, username, password):
        if username in self.users and password == self.users[username].password:
            print("\nYou logged in successfully!")
            login = True
        elif username not in self.users:
            print("This user does not exist.")
            login = False
        else:
            print("This password is incorrect.")
            login = False
        return login
    
    def check_book_presence(self, title): #To think - now key is title but different books can have same title, what is best to be the key
        if title in self.books:
            return True
        else:
            return False
    
    def add_book_qty(self, title, qty):
        self.books[title].quantity += qty
        self.books[title].available += qty
        print(f"{title} is added in quantity: {qty}")

    def add_book(self, book): 
        self.books[book.title] = book
        print(f"New book {book.title} is added to the library in quantity: {book.quantity}")

    def borrow_book(self, title, user):
        if library.check_book_presence(title) == True:
            book = library.books[title]
            if book.available > 0:
                book.available -= 1
                user = library.users[username]
                user.borrowed_books.append(book)
                print(f"You have borrowed {title}.")
            else:
                print(f"Book {title} is currently out of stock. Please wait until it is returned.")
        else:
            print (f"Book {title} is not presented in our library.")

    def return_book(self, title, user):
        book = library.books.get(title)
        if book in user.borrowed_books:
            book.available += 1
            user.borrowed_books.remove(book)
            print(f"You have returned {title}.")
        else:
            print(f"You have not borrowed {title}.")

    def search_book(self, title):
        if library.check_book_presence(title) == True:
            book = library.books[title]
            print("\nNext book is found - ")
            book.show_info()
        else:
            print (f"Book {title} is not presented in our library.")


library = Library()
book = Book("Jekyll and Hyde", "Robert Louis Stevenson", 1886, "Gothic novella", 5)
library.books[book.title] =  book
user =  User("john", "12345")
library.users[user.username] = user

print("\nWelcome to the Library! Please login to continue.\n")
login = False
while login == False:
    username = input("Enter username: ")
    password = input("Enter password: ")
    login = library.login(username, password) #Can be improved - register (unique username), error handling, password security
print("\nAvailable actions:\n"
      "1. Add new book to the library\n"
      "2. Borrow book from the library\n"
      "3. Return book to the library\n"
      "4. Search book")
while True:
    option = int(input("\nSelect an option (enter number in range 1-4): ")) #To add error handling
    match option:
        case 1: #To add error handling
            title = input ("Enter book title: ")
            qty = int(input ("Enter quantity: "))
            if library.check_book_presence(title) == True:
                library.add_book_qty(title, qty)
            else:
                author = input("Enter author: ")
                year = int(input("Enter year: "))
                genre = input("Enter genre: ")
                book = Book(title, author, year, genre, qty)
                library.add_book(book)
        case 2:
            title = input("Please enter the title of the book you would like to borrow:  ") #to add - handle that user cannot borrow same book 
            library.borrow_book(title, user)
        case 3:
            if len(user.borrowed_books) == 0:
                print("You have not borrowed any books.")
                continue
            print("You currently have borrowed:")
            for book in user.borrowed_books:
                print(book.title)
            title = input("Please enter the title of the book you would like to return:  ")
            library.return_book(title, user)
        case 4:
            title = input("You can find out if a book is available in our library. Please enter the title: ")
            library.search_book(title)
        case _:
            print(f"{option} is not recognized.")


#To think:
#1) return to menu after each action
#2) split tests to another file