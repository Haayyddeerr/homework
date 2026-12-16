n = int(input())
best = None
for i in range(n):
    name, score_text = input().split()
    record = (name, int(score_text))
    if best is None or record[1] > best[1]:
        best = record
if best is None:
    print("No records")
else:
    print(f"Best: {best[0]} {best[1]}")