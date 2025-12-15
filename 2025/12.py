import re

with open('12.txt') as f:
    *shapes, regions = f.read().split('\n\n')

shapes = [[1 if col == '#' else 0 for row in shape.splitlines()[1:] for col in row] for shape in shapes]
regions = [list(map(int, re.findall('\\d+', row))) for row in regions.splitlines()]

print('Part 1:', sum(1 for w, h, *counts in regions if w * h >= sum(counts) * 9))