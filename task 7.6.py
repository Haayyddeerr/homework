t = 0

while True:
    print("1 - Add a number")
    print("2 - Show the total")
    print("3 - Reset")
    print("0 - Exit")

    c = input("Choose an option: ")

    if c == "1":
        n = float(input("Enter a number: "))
        t += n

    elif c == "2":
        print("Total:", t)

    elif c == "3":
        t = 0
        print("Total reset")

    elif c == "0":
        break

    else:
        print("Unknown option")
