from admin import Admin

class OperationsManager:
    def __init__(self):
        self.admin = Admin()

    def show_options(self) -> int:
        print("\nMain Menu: ")
        options = [
            "Add a book",
            "Add user",
            "List all books",
            "Search book",
            "Borrow book",
            "Return book",
            "List users who borrowed books",
            "List all users",
            "Exit"
        ]
        for slno, option in enumerate(options, 1):
            print(f"{slno}. {option}")

        return len(options)

    @staticmethod
    def validate_int_input(msg, start=0, end=None):
        while True:
            inp = input(msg)

            if not inp.isdecimal():
                print("Invalid input. Try again!")
                continue

            inp = int(inp)

            if inp < start or (end is not None and inp > end):
                print("Invalid range. Try again!")
                continue

            return inp

    @staticmethod
    def get_choice(no_of_options):
        msg = f"Enter your choice (1 - {no_of_options}): "
        return OperationsManager.validate_int_input(msg, 1, no_of_options)

    @staticmethod
    def validate_str_input(msg):
        while True:
            inp = input(msg).strip()

            if not inp:
                print("Cannot be empty. Try again!")
                continue

            return inp

    def add_book(self):
        book_name = self.validate_str_input("Enter the book name: ")
        book_qty = self.validate_int_input("Enter the book quantity: ", 1)
        result = self.admin.add_book(book_name, book_qty)
        print(result)

    def add_user(self):
        user_name = self.validate_str_input("Enter user name: ")
        result = self.admin.add_user(user_name)
        print(result)

    def list_books(self):
        result = self.admin.list_all_books()
        print(result)

    def search_book(self) -> list | None:
        book_name = self.validate_str_input("Enter book name: ")
        result = self.admin.find_book(book_name)
        if result:
            for i, book_name in enumerate(result, 1):
                print(f"{i}. {book_name}")
            return result
        else:
            print("No matching books available.")

    def borrow_book(self):
        user_name = self.validate_str_input("Enter user name: ")
        user = self.admin.find_user(user_name)

        if not user:
            return print("User not registered.")

        matched_books = self.search_book()
        if isinstance(matched_books, list):
            choice = self.get_choice(len(matched_books))
            result = self.admin.borrow_book(user_name, matched_books[choice-1])
            print(result)

    def return_book(self):
        user_name = self.validate_str_input("Enter user name: ")
        user = self.admin.find_user(user_name)

        if not user:
            return print("User not registered.")

        books_borrowed = self.admin.users[user]
        if not books_borrowed:
            return print(f"User {user.name} has not borrowed any books.")

        print(f"Books borrowed by User {user.name}:")
        for i, book in enumerate(books_borrowed, 1):
            print(f"{i}. {book}")

        choice = self.get_choice(len(books_borrowed))
        book = books_borrowed[choice - 1]

        result = self.admin.return_book(user, book)
        print(result)

    def list_users_who_borrowed(self):
        result = self.admin.list_users_who_borrowed()
        print(result)

    def list_all_users(self):
        result = self.admin.list_all_users()
        print(result)

    def run(self):
        while True:
            no_of_options = self.show_options()
            choice = self.get_choice(no_of_options)

            if choice == 1:
                self.add_book()

            elif choice == 2:
                self.add_user()

            elif choice == 3:
                self.list_books()

            elif choice == 4:
                self.search_book()

            elif choice == 5:
                self.borrow_book()

            elif choice == 6:
                self.return_book()

            elif choice == 7:
                self.list_users_who_borrowed()

            elif choice == 8:
                self.list_all_users()

            elif choice == 9:
                break