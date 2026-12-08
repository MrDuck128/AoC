from math import isqrt

with open('08.txt') as f:
    seed, passStart, passLen = [int(x.split()[-1]) if i != 0 else x.split()[-1] for i, x in enumerate(f.read().splitlines())]

def getChar(seed, pos):
    seedLen = len(seed)

    while pos >= seedLen:
        n = 1 + (isqrt(1 + 8*(pos - seedLen)) - 1) // 2
        prevLen = seedLen + n*(n-1)//2
        pos = 2*n - 2 - (pos - prevLen)

    return seed[pos]

print('Part 1:', ''.join(getChar(seed, i) for i in range(passStart - 1, passStart - 1 + passLen)))
print('Part 2:', ''.join(getChar(seed, i) for i in range(passStart - 1 + 100000000000000, passStart - 1 + 100000000000000 + passLen)))