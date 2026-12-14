from collections import defaultdict, Counter

with open('7.txt', mode='r') as f:
    text = f.read().strip().split('\n')

points = defaultdict(tuple)
missing = []
shovel = None
real = []

for l in text:
    if 'at' in l:
        name, _, _, cord = l.split(' ')
        points[name] = tuple(map(int, cord.split(',')))
        real.append(name)

    else:
        missing.append(l)
        real.append(l.split()[0])

while missing:
    m = missing.pop(0)

    if 'from' in m:
        name, _, cord, _, ref = m.split()
        if ref not in real:
            if name in real: real.remove(name)
            continue

        if ref in points:
            dx, dy = map(int, cord.split(','))
            refx, refy = points[ref]
            points[name] = (refx + dx, refy + dy)

        else:
            missing.append(m)

    elif 'between' in m:
        name, _, _, a, _, b = m.split()
        if a not in real or b not in real:
            if name in real: real.remove(name)
            continue

        if a in points and b in points:
            x1, y1 = points[a]
            x2, y2 = points[b]

            x = min(x1, x2) + ((max(x1, x2) - min(x1, x2)) // 2)
            y = min(y1, y2) + ((max(y1, y2) - min(y1, y2)) // 2)

            points[name] = (x, y)

        else:
            missing.append(m)

print(f'Part 1: {points['SHOVEL'][0]},{points['SHOVEL'][1]}')