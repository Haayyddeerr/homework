n = int(input())
seen = set()
repeated = set()
for _ in range(n):
    row, seat = [int(value) for value in input().split()]
    booking = (row, seat)
    if booking in seen:
        repeated.add(booking)
    else:
        seen.add(booking)
print(f"Unique seats: {len(seen)}")
print(f"Repeated: {sorted(repeated)}")
print(f"Extra bookings: {n - len(seen)}")