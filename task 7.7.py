import random
n = random.randint(1, 100)
t = 0
g = 0
while True:
    g = int(input("Guess a number (1-100): "))
    if g < 1 or g > 100:
        print("Please enter a number between 1 and 100.")
        continue
    t += 1
    if g < n:
        print("higher")
    elif g > n:
        print("lower")
    else:
        print("Correct!")
        print("You got it in", t, "tries.")
