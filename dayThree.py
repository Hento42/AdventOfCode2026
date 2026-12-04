theFile = open("dayThree.txt","r")
fileLines = theFile.readlines()

trees = [[False for x in range (len(fileLines))] for y in range (len(fileLines[0].strip("\n")))]
row = 0

for line in fileLines:
    column = 0
    line = line.strip("\n")
    for space in line:
        if space == "#":
            trees[row][column] = True
        column += 1
    row += 1
    
def getSmaller(row,column,height,width):
    if height-row > width-column:
        return width-column
    else:
        return height-row

height = len(trees)
width = len(trees[0])
count = 0

for a in range(height):
    for b in range(width):
        if trees[a][b]:
            for c in range (1,getSmaller(a,b,height,width)):
                if trees[a][b+c] and trees[a+c][b] and trees[a+c][b+c]:
                    count += 1

print(count)

rot = 0
sqs = [[]]

for a in range(height):
    for b in range(width):
        if trees[a][b]:
            for c in range(1,height):
                for d in range (1,height):
                    try:
                        if trees[a+c][b+d] and trees[a+c+d][b+d-c] and trees[a+d][b-c] and (b+d-c) >= 0 and (b-c) >= 0:
                            rot += 1
                    except:
                        pass
                    
print(count + rot)
