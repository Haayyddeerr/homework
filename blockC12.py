books=["Harry Potter","Game Of Thrones","Bonnie and Clyde","Quran"]
print(books)
pos1=int(input("Choose the position of the book you want to move : "))
pos2=int(input("Choose the position you want to move it to : "))
holder=books.pop(pos1)
books.insert(pos2,holder)
print(books)