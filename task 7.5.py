test = 0

while test < 3:
    age = input("Enter your age: ")

    if age.isdigit() and 0 <= int(age) <= 120:
        print("Valid age:", age)
        break
    else:
        test += 1
        print("Try again")

if test == 3:
    print("Giving up")
