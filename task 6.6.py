password=input("password = ")
if password=="":
    print("invalid")
else:
    if len(password)<8:
        print("weak")
    elif password.isupper() or not password.isalpha():
        print("medium")
    else:
        print("strong")