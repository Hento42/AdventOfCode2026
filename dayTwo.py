theFile = open("dayTwo.txt","r")
fileLine = theFile.readline()

class wayPoints:
    def __init__(self):
        self.items = ["r","o","y","g","b","v"]
        self.length = len(self.items)
        self.pointer = 0
        
    def getCurrent(self):
        return self.items[self.pointer]
    
    def moveRobot(self,newWaypoint):
        step = self.items.index(newWaypoint) - self.pointer
        if step <= 0:
            step += 6
        self.pointer = (self.pointer + step) % 6
        return step
    
ways = list(fileLine)
print(ways)

moves = 0

robot = wayPoints()
for way in ways:
    moves += robot.moveRobot(way)
    
print(moves)

instrs = len(ways)
rs = 0
prev = "r"

for way in ways:
    if way == prev:
        rs += 1
        prev = way
        
instrs -= rs

total = rs*6 + (instrs-5)*6 + 5*5
print(total)
