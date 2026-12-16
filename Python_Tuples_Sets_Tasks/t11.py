registered = {name.lower() for name in input().split()}
n = int(input())
attendance = []
python_attendees = set()
data_attendees = set()
for _ in range(n):
    topic, name = input().split()
    topic = topic.lower()
    name = name.lower()
    attendance.append((topic, name))
    if topic == "python":
        python_attendees.add(name)
    elif topic == "data":
        data_attendees.add(name)
attended = python_attendees | data_attendees
both = python_attendees & data_attendees
exactly_one = python_attendees ^ data_attendees
absent = registered - attended
unexpected = attended - registered
print(f"Attended: {sorted(attended)}")
print(f"Both: {sorted(both)}")
print(f"Exactly one: {sorted(exactly_one)}")
print(f"Absent: {sorted(absent)}")
print(f"Unexpected: {sorted(unexpected)}")
print(f"Unique visitors: {len(attended)}")