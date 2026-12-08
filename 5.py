from itertools import product

with open('5.txt', mode='r') as f:
    buttons = f.read().strip().replace('[', '').replace(']', '').split()

def findTimer(buttons, existingTimer='0'): 
    if len(buttons) == 0: return existingTimer

    currTimer = existingTimer

    b = buttons[0]

    if b[0] == '*':
        currTimer = str(int(currTimer) * int(b[1:]))

    elif b[0] == '/':
        currTimer = str(int(currTimer) // int(b[1:]))

    elif '->' in b:
        currTimer = currTimer.replace(b[0], b[3])

    elif b == 'oct':
        newTimer = ''
        temp = int(currTimer)
        while(temp > 7):
            newTimer = str(temp % 8) + newTimer
            temp //= 8

        currTimer = str(temp) + newTimer


    elif b == 'bksp':
        currTimer = currTimer[:-1]

    elif currTimer == '0':
        currTimer = b

    else:
        currTimer += b

    if currTimer == '': 
        currTimer = '0'

    if len(currTimer) > 4:
        return '0'

    return findTimer(buttons[1:], currTimer)


# Part 1
possibleTimes = set()

for i in range(1, 4):
    for b in product(buttons, repeat=i):
        possibleTimes.add(int(findTimer(b)))

print('Part 1:', sum(possibleTimes))