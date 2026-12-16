n = int(input())
records = []
for _ in range(n):
    name, score = input().split()
    records.append({'name': name, 'score': int(score)})
passed = [record['name'] for record in records if record['score'] >= 60]
for name in passed:
    print(name)
print(len(passed))

