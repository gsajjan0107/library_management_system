class Book:
    def __init__(self, book_id, name, qty):
        self.id = book_id
        self.name = name
        self.qty = qty

    def __str__(self):
        return self.name