members = set(input().split())
n = int(input())
for i in range(n):
    command, name = input().split()
    if command == "ADD":
        members.add(name)
    elif command == "DISCARD":
        members.discard(name)
    elif command == "REMOVE":
        members.remove(name)
    elif command == "HAS":
        print(f"HAS {name}: {name in members}")
print(f"Final: {sorted(members)}")