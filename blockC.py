n=float(input("Enter the value: "))

m=n
km=n/1000
cm=n*100
mm=n*1000

s=n
mi=n/60
h=n/3600

b=n
kb=n/1024
mb=n/1024**2

print(f"----UNIVERSAL CALCULATOR----")

print(f"Length :  ")
print(f"Meters =  {m:.2f}")
print(f"Kilometers =  {km:.2f}")
print(f"Centimeters =  {cm:.2f}")
print(f"Millimeters =  {mm:.2f}")

print(f"Time :  ")
print(f"Seconds =  {s:.2f}")
print(f"Minutes =  {mi:.2f}")
print(f"Hours =  {h:.2f}")

print(f"Data :  ")
print(f"Bytes =  {b:.2f}")
print(f"KiloBytes =  {kb:.2f}")
print(f"MegaBytes =  {mb:.2f}")    