w=input("word : ")
n=len(w)
if n%2==0:
    print(w[n//2-1:n//2+1])
else:
    print(w[n//2:n//2+1])