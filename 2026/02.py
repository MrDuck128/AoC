from collections import Counter

with open("02.txt") as f:
    data = f.read().strip()

d = {x: i for i, x in enumerate('roygbv')}

part1 = 0
for curr, next_ in zip('r' + data, data):
    part1 += ((d[next_] - d[curr]) % len(d)) or 6
    
print('Part 1:', part1)

c = Counter(data)
order = list(reversed(d))
order = order[-1:] + order[:-1]

c['r'] += 1
part2 = 0
last = 'r'
for curr in order:
    if curr not in c: continue
    if curr != last:
        part2 += ((d[curr] - d[last]) % len(d))
        last = curr
        
    part2 += (c[curr] - 1) * len(d)
        
print('Part 2:', part2)