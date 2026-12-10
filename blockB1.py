import math
w = float(input("Enter your weight (kg): "))
h = float(input("Enter your height (m): "))
kwh = float(input("Enter electricity usage (kWh): "))
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))
bmi = w / h ** 2
d = b ** 2 - 4 * a * c
print("underweight" if bmi < 18.5 else "normal" if bmi < 25 else "overweight" if bmi < 30 else "obese")
print(kwh * 5.0 if kwh <= 100 else 100 * 5.0 + (kwh - 100) * 6.5 if kwh <= 300 else 100 * 5.0 + 200 * 6.5 + (kwh - 300) * 8.0)
print(f"Two roots: {(-b + math.sqrt(d)) / (2 * a)}, {(-b - math.sqrt(d)) / (2 * a)}" if d > 0 else f"One root: {-b / (2 * a)}" if d == 0 else "no real roots")