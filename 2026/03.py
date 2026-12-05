with open('03.txt') as f:
    data = f.read().splitlines()

corners = [(i, j) for i in range(len(data)) for j in range(len(data[0])) if data[i][j] == '#']
cornersSet = set(corners)

def isSquare(A, B):
    global part1, part2
    
    (x1, y1), (x2, y2) = A, B
    
    if x2 < x1 or y2 < y1: return
    
    dx = x2 - x1
    dy = y2 - y1
     
    if dy == 0:
        if (x1, y1 + dx) in cornersSet and (x2, y1 + dx) in cornersSet: 
            part1 += 1
    elif dx != 0:
        if (x1 + dy, y1 - dx) in cornersSet and (x2 + dy, y2 - dx) in cornersSet:
            part2 += 1

part1 = part2 = 0

for i, corner in enumerate(corners):
    for j in range(i+1, len(corners)):
        isSquare(corner, corners[j])
    
print('Part 1:', part1)
print('Part 2:', part2 + part1)