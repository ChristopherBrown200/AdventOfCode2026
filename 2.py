from collections import Counter

with open('2.txt', mode='r') as f:
    program = f.read().strip()

# Part 1
dis = 0

path = 'roygbvroygbv'
prevPoint = 'r'

for point in program:
    curr = path.index(prevPoint)
    nex = path.index(point, curr+1)
    dis += nex - curr

    prevPoint = point

print('Part 1:', dis)

# Part 2
instructions = Counter(program)
dis = instructions['r'] * 6
for i in 'oygbv':
    dis += instructions[i] * 6 - 1

print('Part 2:', dis)