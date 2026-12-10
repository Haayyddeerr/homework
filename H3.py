guests = {'ann', 'bob'}
guests.add('cy')
guests.update({'bob', 'dan'})
guests.discard('eve')
guests.remove('ann')
print('Guests:', sorted(guests))
