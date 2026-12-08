from itertools import product
from functools import cache

with open('5.txt', mode='r') as f:
    buttons = f.read().strip().replace('[', '').replace(']', '').split()

# Part 1: Brute force check of all possible combinations for presses
@cache
def findTimer(buttons):
    currTimer = '0'
    if len(buttons) != 1:
        currTimer = findTimer(buttons[1:])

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
        if currTimer == '': currTimer = '0'

    elif currTimer == '0':
        currTimer = b

    else:
        currTimer += b

    if len(currTimer) > 4:
        return '0'

    return currTimer

possibleTimes = set()

for i in range(1, 4):
    for b in product(buttons, repeat=i):
        possibleTimes.add(int(findTimer(b)))

print('Part 1:', sum(possibleTimes))

# Part 2: BFS check until no new outcomes are found
def press(timer, button):
    if b[0] == '*':
        timer = str(int(timer) * int(b[1:]))

    elif b[0] == '/':
        timer = str(int(timer) // int(b[1:]))

    elif '->' in b:
        timer = timer.replace(b[0], b[3])

    elif b == 'oct':
        newTimer = ''
        temp = int(timer)
        while(temp > 7):
            newTimer = str(temp % 8) + newTimer
            temp //= 8

        timer = str(temp) + newTimer

    elif b == 'bksp':
        timer = timer[:-1]
        if timer == '': timer = '0'

    elif timer == '0':
        timer = b

    else:
        timer += b

    if len(timer) > 4:
        return '0'

    return timer

possibleTimes = set()
prevTimers = {'0'}

while prevTimers:
    newTimers = set()
    for t in prevTimers:
        for b in buttons:
            new = press(t, b)
            if new not in possibleTimes:
                possibleTimes.add(new)
                newTimers.add(new)
    prevTimers = newTimers

print('Part 2:', sum(int(t) for t in possibleTimes))