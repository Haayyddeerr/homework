a=input("word 1 :  ")
b=input("word 2 :  ")
test=False
if len(a)==len(b):
    for k in range(len(a)):
        if a[k:]+a[:k]==b:
            print("shift = ",k)
            test=True
            break
if not test:
    print("not a rotation")