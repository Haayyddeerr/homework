required = {'python', 'git'}
entered_text = ' python SQL python '
entered = set(entered_text.lower().split())
missing = required - entered
extra = entered - required
ready = len(missing) == 0
print('Ready:', ready)
print('Missing:', sorted(missing))
print('Extra:', sorted(extra))
