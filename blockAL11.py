#palindrome
w=input("word : ")
print(w[0]+w[-1])
print(w[1:-1])
print("Palindrome" if w==w[::-1] else "Not Palindrome")
#snake_case
print("Hello Big World".lower().replace(" ","_"))
#date_format
d=input("date : ")
a=d.split(".")
l=a[::-1]
print("-".join(l))