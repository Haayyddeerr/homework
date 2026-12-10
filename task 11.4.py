s=input("Sentence : ")
s=s.strip()
s=s[0].upper()+s[1:]
if s.endswith(".")==False:
    s=s+"."
nw=len(s.split())
nv=s.lower().count("a")+s.lower().count("e")+s.lower().count("i")+s.lower().count("o")+s.lower().count("u")
pos=s.lower().find("text")
print(f"{s} \n has {nw} words, {nv} vowels and the position of text is {pos}")