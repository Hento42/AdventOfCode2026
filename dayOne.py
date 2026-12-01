theFile = open("dayOne.txt","r")
fileLines = theFile.readlines()

numDict = {}

for line in fileLines:
    if int(line.strip("\n")) in numDict.keys():
        numDict[int(line.strip("\n"))] += 1
    else:
        numDict[int(line.strip("\n"))] = 1


numDict = dict(sorted(numDict.items(), key=lambda item: item[1]))
        
print(numDict)

print(list(numDict.keys())[-1]*list(numDict.keys())[-2]*list(numDict.keys())[-3])

print(list(numDict.keys())[0]*list(numDict.keys())[1]*list(numDict.keys())[2])

theFile.close()