import json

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

    def load_books(self, books):
        try:
            with open(books, 'r') as bf:
                books_data = json.load(bf)
                for book_info in books_data:
                    book = Book(book_info['title'], book_info['author'], book_info['year'],
                                book_info['genre'], book_info['quantity'])
                    self.books[book.title] = book
        except FileNotFoundError:
            print(f"Error: The file {books} was not found. Data cannot be loaded.")
            exit()

    def load_users(self, users):
        try:
            with open(users, 'r') as uf:
                users_data = json.load(uf)
                for user_info in users_data:
                    user = User(user_info['username'], user_info['password'])
                    self.users[user.username] = user
        except FileNotFoundError:
            print(f"Error: The file {users} was not found. Data cannot be loaded.")
            exit()

    def login(self, username, password):
        if username in self.users and password == self.users[username].password:
            print("\nYou logged in successfully!")
            login = True
        elif username not in self.users:
            print("This user does not exist.")
            login = False
            reg_option = input("\nWould you like to register? (Y/N): ")
            if reg_option == 'Y' or reg_option == 'y':
                if self.register() == True:
                    login = True
                else:
                    login = False
            elif reg_option == 'N' or reg_option == 'n':
                print("You cannot login in library without and account. Exiting the program.")
                exit()
            else:
                print(f"{reg_option} is not recognized.")
                login = False
        else:
            print("This password is incorrect.")
            login = False
        return login
    
    def register(self):
        new_username = input("Please enter your username for registration: ")
        new_password = input("Please enter your password for registration: ")
        if new_username in library.users:
            print("This username is already taken. Registration failed.\n")
            return False
        new_user = User(new_username, new_password)
        library.users[username] = new_user
        print("You have registered successfully! You are automatically logged in.")
        return True
    
    def check_book_presence(self, title):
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

    def borrow_book(self, user):
        title = input("Please enter the title of the book you would like to borrow:  ")
        if title in user.borrowed_books:
            print("You cannot borrow this book because you have already borrowed it.")
        else:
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

    def return_book(self, user):
        if len(user.borrowed_books) == 0:
            print("You have not borrowed any books.")
        else:
            print("You currently have borrowed:")
            for book in user.borrowed_books:
                print(book.title)
            title = input("Please enter the title of the book you would like to return:  ")
            book = library.books.get(title)
            if book in user.borrowed_books:
                book.available += 1
                user.borrowed_books.remove(book)
                print(f"You have returned {title}.")
            else:
                print(f"You have not borrowed {title}.")

    def search_book(self):
        title = input("You can find out if a book is available in our library. Please enter the title: ")
        if library.check_book_presence(title) == True:
            book = library.books[title]
            print("\nNext book is found - ")
            book.show_info()
        else:
            print (f"Book {title} is not presented in our library.")


library = Library()
library.load_books('books.json') #To add - error handling
library.load_users('users.json') #To add - error handling

print("\nWelcome to the Library! Please login to continue.")
login = False
while login == False:
    username = input("\nEnter username: ")
    password = input("Enter password: ")
    login = library.login(username, password) #Can be improved password security
user = library.users[username]
print("\nAvailable actions:\n"
      "1. Add new book to the library\n"
      "2. Borrow book from the library\n"
      "3. Return book to the library\n"
      "4. Search book")
while True:
    option = input("\nSelect an option (enter number in range 1-4) or enter X to close the program: ")
    match option:
        case '1':
            title = input ("Enter book title: ")
            qty = (input ("Enter quantity: "))
            if qty.isdigit():
                if library.check_book_presence(title) == True:
                    library.add_book_qty(title, qty)
                else:
                    author = input("Enter author: ")
                    year = input("Enter year: ")
                    if year.isdigit():
                        year = int(year)
                        if 9999 >= year >= 1:
                            genre = input("Enter genre: ")
                            book = Book(title, author, year, genre, qty)
                            library.add_book(book)
                        else:
                            print("Year can be between 1 and 9999.")
                    else:
                        print("Year must be a whole number.")
            else:
                print("Quantity must be a whole number.")
        case '2':
            library.borrow_book(user)
        case '3':
            library.return_book(user)
        case '4':
            library.search_book()
        case 'X' | 'x':
            print("Thank you for using the Library!")
            break
        case _:
            print(f"{option} is not recognized.")

'''
Possible further improvements:
-password security
-book key
-search (author, genre, etc)
'''
