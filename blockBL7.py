balance = float(input("Starting balance: "))
deposit = float(input("Monthly deposit: "))
interest = float(input("Interest rate per year (%): "))
target = float(input("Savings target: "))

months = 0
monthly_interest = interest / 100 / 12

while balance < target:
    balance += deposit
    balance += balance * monthly_interest
    months += 1

print("Months:", months)
print("Final balance:", round(balance, 2))



n = int(input("Enter n: "))
steps = 0

while n != 1:
    if n % 2 == 0:
        n //= 2
    else:
        n = 3 * n + 1

    steps += 1

print("Steps:", steps)



correct_password = "python123"
attempts = 0
password = ""

while password != correct_password and attempts < 5:
    password = input("Enter password: ")
    attempts += 1

if password == correct_password:
    print("Access granted")
else:
    print("Locked out")
