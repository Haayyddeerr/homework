gb={}
while True:
    cmd=input("Command : ")
    if cmd=='0':
        break
    else:
        if cmd.lower()=="add student":
            while True:
                name=input("Name = ")
                ID=input("ID = ")
                if ID not in gb:
                    gb[ID]={"name" :name,"scores" :[]}
                    break
        elif cmd.lower()=="add grade":
            while True:
                ID=input("ID = ")
                score=int(input("Score = "))
                if ID in gb and 0<=score<=100:
                    gb[ID]["scores"].append(score)
                    break         
        if len(list(gb))==0:
            print("No Students")
        else:
            total=0
            for ID,records in gb.items():
                if len(records["scores"])==0:
                    print(f"ID = {ID}, Name = {records["name"]}, Score = No grades")
                else:
                    for v in records["scores"]:
                        total+=v
                    print(f"ID = {ID}, Name = {records["name"]}, Score = {total/len(records["scores"]):.1f}")