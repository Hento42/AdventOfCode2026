theFile = open("dayFour.txt","r")
fileLines = [l.strip() for l in theFile.readlines()]

def split(s,l):
    s = s + "?"*(l-len(s)%l)
    ss = [tuple(s[i:i+l]) for i in range(0, len(s),l)]
    return(ss)
    
def colCheck(rows):
    valid = True
    for i in range(len(rows[0])):
        curVal = "?"
        for row in rows:
            if curVal == "?" and row[i] != "?":
                curVal = row[i]
            elif row[i] != curVal and row[i] != "?":
                valid = False
    return valid
            
def lineCheck(line):
    instr = 1
    while not colCheck(split(line,instr)):
        instr += 1
    return instr

total = 0
for line in fileLines:
    total += lineCheck(line)
print(total)

fileLine = ''.join(fileLines)
print(lineCheck(fileLine))