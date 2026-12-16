class Book:
    def __init__(self,title,author,pages):
        self.title=title
        self.author=author
        self.pages=pages

    def info(self):
        return f"{self.title}--{self.author} ({self.pages})"
    
    def is_long(self):
        if self.pages>300:
            return True
        else:
            return False
        
def long_books(books):
    l=[]
    for book in books:
        if book.pages>300:
            l.append(book.title)
    return l

book1=Book("Python","Ann",300)
book2=Book("Java","Iskander",301)

books=[Book("Python","Ann",300),Book("Java","Iskander",301)]

print(long_books(books))