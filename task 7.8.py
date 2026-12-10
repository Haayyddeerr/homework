balance = 1000
correct_pin = 1234
wrong_attempts = 0
operations = 0
# PIN check
while wrong_attempts < 3:
    pin = int(input("Enter your 4-digit PIN: "))

    if pin == correct_pin:
        print("PIN correct.")
        break
    else:
        wrong_attempts += 1
        print("Wrong PIN.")

if wrong_attempts == 3:
    print("Card blocked")
else:
    # ATM menu
    while True:
        print("1 - Balance")
        print("2 - Withdraw")
        print("3 - Deposit")
        print("0 - Exit")

        choice = int(input("Choose an option: "))

        if choice == 1:
            print("Balance:", balance)
            operations += 1

        elif choice == 2:
            amount = int(input("Enter withdrawal amount: "))

            if amount % 100 != 0:
                print("Amount must be a multiple of 100.")
            elif amount > balance:
                print("Insufficient balance.")
            elif amount > 500:
                print("Maximum withdrawal is 500.")
            else:
                balance -= amount
                print("Withdrawal successful.")
                print("New balance:", balance)
                operations += 1
        elif choice == 3:
            amount = int(input("Enter deposit amount: "))

            if amount <= 0:
                print("Invalid deposit.")
            else:
                balance += amount
                print("Deposit successful.")
                print("New balance:", balance)
                operations += 1

        elif choice == 0:
            print("Exiting...")
            break

        else:
            print("Invalid option.")

    print("Summary: operations =", operations, "| final balance =", balance)
