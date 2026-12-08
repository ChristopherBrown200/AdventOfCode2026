with open('5.txt') as f:
    buttons = f.read().strip().replace('[', '').replace(']', '').split()


def press(timer, b):
    if b[0] == '*':
        timer = str(int(timer) * int(b[1:]))
    elif b[0] == '/':
        timer = str(int(timer) // int(b[1:]))
    elif '->' in b:
        timer = timer.replace(b[0], b[3])
    elif b == 'oct':
        n, digits = int(timer), ''
        while n > 7:
            digits = str(n % 8) + digits
            n //= 8
        timer = str(n) + digits
    elif b == 'bksp':
        timer = timer[:-1]
    elif timer == '0':
        timer = b
    else:
        timer += b

    if timer == '':
        timer = '0'
    if len(timer) > 4:
        return '0'
    return timer


def reachable(max_presses=None):
    seen = set()
    frontier = {'0'}
    presses = 0
    while frontier and (max_presses is None or presses < max_presses):
        nxt = set()
        for t in frontier:
            for b in buttons:
                n = press(t, b)
                if n not in seen:
                    seen.add(n)
                    nxt.add(n)
        frontier = nxt
        presses += 1
    return {int(t) for t in seen}


print('Part 1:', sum(reachable(3)))
print('Part 2:', sum(reachable()))