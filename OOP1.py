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
book1=Book("Python","Ann",300)
book2=Book("Java","Iskander",301)
print(book2.info())
print(book1.is_long())
print(book2.is_long())