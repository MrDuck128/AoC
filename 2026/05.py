with open('05.txt') as f:
    buttons = [button[1:-1] for button in f.read().strip().split(' ')]

def pressButton(value, button):
    if button[0] == '*':
        value = value * int(button[1:])
    elif button[0] == '/':
        value = value // int(button[1:])
    elif button[0] == 'o':
        value = int(oct(value)[2:])
    elif button[0] == 'b':
        value = value // 10
    elif '->' in button:
        nums = button.split('->')
        value = int(str(value).replace(*nums))
    else:
        value = int(str(value) + button)

    return value

Q = [(0, 0)]
seen = {0}
part1 = 0

while Q:
    value, presses = Q.pop(0)

    if not part1 and presses > 2: part1 = sum(seen)

    for button in buttons:
        newValue = pressButton(value, button)

        if newValue > 9999 or newValue in seen: continue

        seen.add(newValue)
        Q.append((newValue, presses+1))

print('Part 1:', part1)
print('Part 2:', sum(seen))