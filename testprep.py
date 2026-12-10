count=total=largest=0
while True:
    n=int(input("Number = "))
    if n<0:
        break
    count+=1
    total+=n
    if n>largest:
        largest=n
    print(n, "multiple of 3" if n%3==0 else "no")
print(f"Count {count}, Sum {total} and Largest {largest}")
