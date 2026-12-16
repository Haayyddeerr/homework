n = int(input())
bookings = {}
for _ in range(n):
    row, seat = map(int, input().split())
    key = (row, seat)
    bookings[key] = bookings.get(key, 0) + 1
print(len(bookings))
for seat, count in bookings.items():
    if count > 1:
        print(seat, count)

