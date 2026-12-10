bookings = [(1, 2), (1, 3), (1, 2), (2, 1), (1, 3), (1, 3)]
seat_ids = set(bookings)
repeated_seat_ids = set()
for seat in seat_ids:
    if bookings.count(seat) > 1:
        repeated_seat_ids.add(seat)
extra_records = len(bookings) - len(seat_ids)
print('Unique seats:', len(seat_ids))
print('Repeated seat IDs:', sorted(repeated_seat_ids))
print('Extra records:', extra_records)
