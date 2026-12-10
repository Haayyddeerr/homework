w = input().split()
d = {}
for word in w:
    l = len(word)
    if l not in d:
        d[l] = []
    d[l].append(word)
print(d)