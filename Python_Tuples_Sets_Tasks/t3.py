n = int(input())
students = []
for i in range(n):
    name, score = input().split()
    students.append((name, int(score)))
passed = [name for name, score in students if score >= 60]
print(f"Passed: {passed}")