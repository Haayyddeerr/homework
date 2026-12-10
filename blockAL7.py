n = 2
while n <= 50:
    print(n, end=" ")
    n += 2
print()

n = int(input("Enter n: "))
if n < 0:
    print("Invalid: n must be 0 or greater.")
else:
    product = 1
    n = 1

    while n <= n:
        product *= n
        n += 1

    print("Factorial:", product)


n = int(input("Enter a number: "))
reverse = 0
while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10
print("Reversed:", reverse)


n = 1
i = 0
while n * n < 500:
    print(n * n, end=" ")
    i += 1
    n += 1
print()
print("There were", i, "squares.")


i = 0
largest = None
n = int(input("Enter a number: "))
while n >= 0:
    i += 1
    if largest is None or n > largest:
        largest = n

    n = int(input("Enter a number: "))
print("Count:", i)
if i > 0:
    print("Largest:", largest)
else:
    print("No non-negative numbers were entered.")