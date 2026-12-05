with open('04.txt') as f:
    data = f.read().splitlines()

def findPatternLength(barcode):
    for pattLen in range(1, len(barcode)+1):
        d = ['?'] * pattLen
        
        for i, inst in enumerate(barcode, start=1):
            if inst == '?': continue
            elif d[i % pattLen] not in ('?', inst): break
            else: d[i % pattLen] = inst
        else: return pattLen 

print('Part 1:', sum(findPatternLength(barcode) for barcode in data))
print('Part 2:', findPatternLength(''.join(data)))