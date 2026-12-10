registered = {'ann', 'bob', 'cy', 'dan'}
logs = [
    (' Python ', 'Ann'), ('python', 'BOB'),
    ('Data', 'bob'), ('data', 'Cy'),
    ('python', 'ann'), ('data', 'Eve')
]
python_attendees = set()
data_attendees = set()
for topic, person in logs:
    topic = topic.strip().lower()
    person = person.strip().lower()
    if topic == 'python':
        python_attendees.add(person)
    elif topic == 'data':
        data_attendees.add(person)
attended_both = python_attendees & data_attendees
attended_exactly_one = python_attendees ^ data_attendees
attended_any = python_attendees | data_attendees
absent_registrants = registered - attended_any
unexpected_visitors = attended_any - registered
print('Python attendees:', sorted(python_attendees))
print('Data attendees:', sorted(data_attendees))
print('Attended both topics:', sorted(attended_both))
print('Attended exactly one topic:', sorted(attended_exactly_one))
print('Absent registrants:', sorted(absent_registrants))
print('Unexpected visitors:', sorted(unexpected_visitors))
print('Unique attendees:', len(attended_any))
