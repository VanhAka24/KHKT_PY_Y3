class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        
    def display_info(self):
        print(f"Sách: '{self.title}' | Tác giả: {self.author} | Năm XB: {self.year}")

book1 = Book("Nhà Giả Kim", "Paulo Coelho", 1988)
book2 = Book("Harry Potter", "J.K. Rowling", 1997)

book1.display_info()
book2.display_info()