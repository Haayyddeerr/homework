s=input()
k=int(input())
print(s[:k]+len(s[k:-k])*"*"+s[-k:])