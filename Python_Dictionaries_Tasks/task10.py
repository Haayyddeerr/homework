n = int(input())
courses = {}
for _ in range(n):
    course, student, score = input().split()
    if course not in courses:
        courses[course] = []
    courses[course].append(int(score))
for course, scores in courses.items():
    average = sum(scores) / len(scores)
    print(course, len(scores), f'{average:.1f}')

