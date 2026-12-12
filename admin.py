from book import Book
from user import User

class Admin:
    def __init__(self):
        self.books = []
        self.book_id = 0
        self.users = {}
        self.user_id = 0

    def add_book(self, book_name, book_qty) -> str:
        for book in self.books:
            if book.name.lower() == book_name.lower():
                book.qty += book_qty
                return "This book already exists. Quantity updated."

        self.book_id += 1
        new_book = Book(self.book_id, book_name, book_qty)
        self.books.append(new_book)
        return "Book added successfully."

    def list_all_books(self) -> str:
        if not self.books:
            return "No books available."

        display_str = "Book list:"
        for book in self.books:
            display_str += f"\n - {book.name} (Available: {book.qty})"

        return display_str

    def find_book(self, book_name) -> list[Book]:
        return [book for book in self.books if book_name.lower() in book.name.lower()]

    def add_user(self, user_name) -> str:
        user_name = user_name.lower()
        for user in self.users:
            if user.name == user_name:
                return "User already registered."

        self.user_id += 1
        new_user = User(self.user_id, user_name)
        self.users[new_user] = []
        return "User registered successfully."

    def find_user(self, user_name) -> User | None:
        for user in self.users:
            if user.name == user_name.lower():
                return user

        return None

    def borrow_book(self, user_name, book: Book) -> str:
        user = self.find_user(user_name)
        if not user:
            return "User not registered."

        if book not in self.books:
            return "Book not registered."

        if book.qty < 1:
            return "Book not in stock."

        book.qty -= 1
        self.users[user].append(book)
        return f"User {user_name.capitalize()} borrowed {book}."

    def return_book(self, user: User, book: Book) -> str:
        if user not in self.users:
            return "User not registered."

        for b in self.books:
            if book == b:
                break
        else:
            return "Book not registered."

        if book in self.users[user]:
            book.qty += 1
            self.users[user].remove(book)
        else:
            return f"{user.name.capitalize()} has not borrowed {book}."
        return f"User {user.name.capitalize()} has returned the book {book}"

    def list_users_who_borrowed(self) -> str:
        users_borrowed = [(user, books) for user, books in self.users.items() if books]

        if users_borrowed:
            display_str = ""
            for i, user_books in enumerate(users_borrowed, 1): # here user_books is a tuple (user_obj, list[book_objs])
                display_str += f"\n{i}. User {user_books[0].name.capitalize()} borrowed:"
                for book in user_books[1]:
                    display_str += f"\n- {book}"

            return display_str
        else:
            return "No users have borrowed any books."

    def list_all_users(self) -> str:
        if self.users:
            display_str = "All Registered Users:"
            for user in self.users:
                display_str += f"\n - {user.name.capitalize()}"
            return display_str
        else:
            return "No users registered."
