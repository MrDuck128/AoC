from fractions import Fraction

with open('07.txt') as f:
    data = f.read().splitlines()

equations = []
for line in data:
    match line.split():
        case a, _, _, coords:
            x, y = map(int, coords.split(','))
            equations.append({a: 1, 'x': x, 'y': y})
        case a, _, coords, _, b:
            x, y = map(int, coords.split(','))
            equations.append({a: 1, b: -1, 'x': x, 'y': y})
        case a, _, _, b, _, c:
            equations.append({a: 2, b: -1, c: -1, 'x': 0, 'y': 0})

equations = [{k: Fraction(v) for k, v in eq.items()} for eq in equations]
locations = sorted({k for eq in equations for k in eq if k not in ('x', 'y')})

for eq in equations:
    for pivot in locations:
        if eq.get(pivot, 0) != 0:
            break
    else:
        continue
    
    scale = eq[pivot]
    for k in eq:
        eq[k] /= scale

    for other in equations:
        if other is not eq and other.get(pivot, 0) != 0:
            scale = other[pivot]
            for k, v in eq.items():
                other[k] = other.get(k, Fraction(0)) - scale * v

solved = {}
for eq in equations:
    active = [k for k in locations if eq.get(k, 0) != 0]
    if len(active) == 1:
        solved[active[0]] = f'{eq['x']},{eq['y']}'

print('Part 1:', solved['SHOVEL'])
print('Part 2:', solved['X'])