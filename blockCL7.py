choice = ""

while choice != "exit":
    print("Items:")
    print("1 - Water: €1")
    print("2 - Soda: €2")
    print("3 - Chips: €5")
    print("4 - Chocolate: €10")
    print("Type 'exit' to quit.")

    choice = input("Choose an item: ")

    if choice == "exit":
        print("Goodbye!")
        break

    if choice == "1":
        price = 1
        item = "Water"
    elif choice == "2":
        price = 2
        item = "Soda"
    elif choice == "3":
        price = 5
        item = "Chips"
    elif choice == "4":
        price = 10
        item = "Chocolate"
    else:
        print("Invalid choice.")
        continue

    money = 0

    while money < price:
        coin = int(input("Insert coin (1, 2, 5, or 10): "))

        if coin == 1 or coin == 2 or coin == 5 or coin == 10:
            money += coin
            print("Money inserted:", money)
        else:
            print("Invalid coin.")

    change = money - price

    print("Dispensing", item)
    print("Change:", change)
