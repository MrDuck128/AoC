from collections import Counter
from math import prod

with open('01.txt') as f:
	data = [int(x) for x in f.read().splitlines()]
	
c = Counter(data)
	
print('Part 1:', prod(value for value, _ in c.most_common(3)))
print('Part 2:', prod(value for value, _ in c.most_common()[-3:]))