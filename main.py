# 6-m
class Book:
    library_name = "Central Library"
    language = "English"

    def __init__(self, title, author, pages, price):
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price

    def show_book(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Pages: {self.pages}")
        print(f"Price: {self.price}")

    def change_price(self, new_price):
        self.price = new_price

    def add_pages(self, count):
        self.pages += count
book1 = Book("O'tkan kunlar", "Abdulla Qodiriy", 250, 50000)

book1.show_book()

print("\n--- O'zgartirish ---")
book1.change_price(60000)
book1.add_pages(30)

book1.show_book()
