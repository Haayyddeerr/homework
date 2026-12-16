n = int(input())
students = []
for _ in range(n):
    name, score_text = input().split()
    students.append((name, int(score_text)))
top_score = max(score for name, score in students)
top_students = [name for name, score in students if score == top_score]
print(f"Top score: {top_score}")
print(f"Top students: {top_students}")