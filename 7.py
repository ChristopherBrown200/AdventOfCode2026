from collections import defaultdict, Counter

with open('7.txt', mode='r') as f:
    text = f.read().strip().split('\n')

data = defaultdict(list)
# ['c', x, y]
# ['d', dif_x, dif_y, 'refPoint']
# ['b', 'pointA', 'pointB']

for line in text:
    if 'at' in line:
        point, _, _, cords = line.split()
        x, y = map(int, cords.split(','))
        data[point] = ['c', x, y]

    elif 'from' in line:
        point, _, diff, _, ref = line.split()
        dx, dy = map(int, diff.split(','))
        data[point] = ['d', dx, dy, ref]

    elif 'between' in line:
        point, _, _, a, _, b = line.split()
        data[point] = ['b', a, b]
        
def findCordinates(point):
    try:
        typ = data[point][0]
    except:
        print(point)
        exit()
    if typ == 'c':
        _, x, y = data[point]
        return x, y

    elif typ == 'd':
        _, dx, dy, ref = data[point]
        refx, refy = findCordinates(ref)
        data[point] = ['c', refx + dx, refy + dy]
        return refx + dx, refy + dy

    elif typ == 'b':
        _, a, b = data[point]
        x1, y1 = findCordinates(a)
        x2, y2 = findCordinates(b)

        x = min(x1, x2) + ((max(x1, x2) - min(x1, x2)) // 2)
        y = min(y1, y2) + ((max(y1, y2) - min(y1, y2)) // 2)
        data[point] = ['c', x, y]
        return x, y

# Part 1
x, y = findCordinates('SHOVEL')
print(f'Part 1: {x},{y}')

# Part 2 : Not Functional
x, y = findCordinates('X')
print(f'Part 1: {x},{y}')