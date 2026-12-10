#prime
n=int(input("N : "))
while n<2:
    n=int(input("N : "))
for i in range(2,n):
    if n%i==0:
        print(i)
        j=2
        while i%j!=0 and j<=(i//2):
            j+=1
        if j<=(i//2):
            print("not prime")
        else:
            print("prime")
#palindrome
w = input("Word : ")
palindrome = True
for i in range(len(w) // 2):
    if w[i] != w[len(w) - 1 - i]:
        palindrome = False
        break
if palindrome:
    print("Palindrome")
else:
    print("Not Palindrome")
#Run_Length
w = "aaabccdddd"
ch = w[0]
count = 1
for i in range(1, len(w)):
    if w[i] == ch:
        count += 1
    else:
        print(ch + str(count), end=" ")
        ch = w[i]
        count = 1
print(ch + str(count))