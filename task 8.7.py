w=input("word : ")
shift=int(input("shifter : "))
ch=""
for i in range (len(w)):
    ch+=chr((ord(w[i]) - 97 + shift) % 26 + 97)
print(ch)