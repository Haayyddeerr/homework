n = int(input())
people_by_city = {}
for _ in range(n):
    person, city = input().split()
    if city not in people_by_city:
        people_by_city[city] = []
    people_by_city[city].append(person)
print(people_by_city)

