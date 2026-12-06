import math as m

theFile = open("daySix.txt","r")
fileLines = [l.strip() for l in theFile.readlines()]

wires = {}

for line in fileLines:
    line = line.split("-")
    for item in line[1].split(","):
        if int(line[0]) in wires.keys():
            wires[int(line[0])] += [int(item)]
        else:
            wires[int(line[0])] = [int(item)]
        if int(item) in wires.keys():
            wires[int(item)] += [int(line[0])]
        else:
            wires[int(item)] = [int(line[0])]
    

print(wires)
print(len(wires.keys()))

res = {key : val for key, val in wires.items()
                   if len(val) == 2}
print(res)


def bfs(wires,start):
    current = [start]
    visited = [start]
    
    for i in range(m.ceil(m.sqrt(len(wires.keys())))-1):
        new = []
        for light in current:
            for l in wires[light]:
                if l not in visited:
                    new.append(l)
                    visited.append(l)
        current = new
        
    return visited

values = []

for k in res.keys():
    values.append(bfs(wires,k))
print(values)

print(set(values[0]).intersection(values[1]).intersection(values[2]).intersection(values[3]))