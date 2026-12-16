words = input().lower().split()
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
if not counts:
    print('No words')
else:
    most_common = next(iter(counts))
    for word, count in counts.items():
        if count > counts[most_common]:
            most_common = word
    print(most_common, counts[most_common])

