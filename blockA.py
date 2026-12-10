x=float(input("give length in Meters  "))
y=int(input("give time in Minutes  "))
z=float(input("give weight in Kg  "))
km=x/1000
m=x//1609.344
f=(x%1609.344)/3.28084
print(f" {x} Meters = {km}  Kilometers")
print(f" {x} Meters = {m}  Miles and  {f}  Feet ")
h=y//60
mi=y%60
print(f" {y} Minutes is {h} Hours and {mi} Minutes")
wpd=z//2.20462
woz=z%2.20462*16
print(f" {z} Kilograms is {wpd} lbs and {woz:.2f} oz")
print(f" {2**64:,} ")
print(f" {2**64:.2e} ")