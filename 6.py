from math import isqrt
from collections import defaultdict, deque

with open('6.txt', mode='r') as f:
    text = f.read().strip().split('\n')

net = defaultdict(list)

for line in text:
    origin = int(line[:line.index('-')])
    desinations = list(map(int, line[line.index('-')+1:].split(',')))
    net[origin].extend(desinations)
    for d in desinations: net[d].append(origin)

def bfs(net, src):
    dist = {src: 0}
    q = deque([src])
    while q:
        u = q.popleft()
        for v in net.get(u, ()):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist

side = isqrt(len(net))
corners = [l for l in net.keys() if len(net[l]) == 2]

# Part 1
a = corners[0]
da = bfs(net, a)
b = next(c for c in corners if da[c] == side - 1)
db = bfs(net, b)

print('Part 1:', next(l for l in net if da[l] == side - 1 and db[l] == side - 1))

# Part 2
r1 = (47, 30)
r2 = (29, 56)
dx1_2, dy1_2 = r1[0] - r2[0], r1[1] - r2[1]

a, b, c = None, None, None
p1, p2, p3 = None, None, None

for corner in corners:
    a = corner
    b = next(c for c in corners if da[c] == side - 1)
    c = [c for c in corners if da[c] == side - 1 and c != b][0]

    da = bfs(net, a)
    db = bfs(net, b)
    dc = bfs(net, c)
    p1 = ((da[1] + db[1] - side - 1) // 2, (da[1] + dc[1] - side - 1) // 2)
    p2 = ((da[2] + db[2] - side - 1) // 2, (da[2] + dc[2] - side - 1) // 2)

    if dx1_2 == p1[0] - p2[0] and dy1_2 == p1[1] - p2[1]: break

p2026 = ((da[2026] + db[2026] - side - 1) // 2, (da[2026] + dc[2026] - side - 1) // 2)

dx, dy = r1[0] - p1[0], r1[1] - p1[1]

print(f'Part 2: {p2026[0]+dx},{p2026[1]+dy}')