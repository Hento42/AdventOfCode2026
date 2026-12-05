theFile = open("dayFive.txt","r")
fileLine = theFile.readline().split()
fileLine.append("")

total = 0
used = []

def button(ins,time):
    ins = ins.strip("[").strip("]")
    
    if len(ins) == 1:
        if time == 0:
            time = int(ins)
        elif len(str(time)) <= 3:
            time = int(str(time)+str(ins))
    
    elif ins == "":
            pass            
    elif ins[0] == "*":
        if len(str(time*int(ins[1]))) <= 4:
            time = time*int(ins[1])
    elif ins[0] == "/":
        time = time//int(ins[1])
        
    elif ins == "oct":
        if len((str(oct(time)))[2:]) <= 4:
            time = int((str(oct(time)))[2:])
    elif ins == "bksp":
        if len(str(time)) == 1:
            time = 0
        else:
            time = int(str(time)[0:-1])
    else:
        time = int(str(time).replace(ins[0],ins[3]))
    return time
        
        
for a in fileLine:
    for b in fileLine:
        for c in fileLine:
            value = button(c,button(b,button(a,0)))
            if value not in used:
                total += value
                used.append(value)
        
print(total)

results = ["0"]
sameLength = False
fileLine.remove("")
while not sameLength:
    sameLength = True
    for i in range(len(results)):
        for but in fileLine:
            newValue = button(but,int(results[i]))
            if newValue not in results:
                results.append(newValue)
                sameLength = False
    
results = [int(result) for result in results]
print(sum(results))