from itertools import combinations, permutations
from collections import Counter

with open('3.txt', mode='r') as f:
    text = f.read().strip().split('\n')

# Part 1
SquareCount = 0

for r in range(len(text)):
    for c in range (len(text)):
        if text[r][c] == '#':
            for i in range(1, len(text) - max(r, c)):
                if text[r+i][c+i] == '#' and text[r+i][c] == '#' and text[r][c+i] == '#':
                    SquareCount += 1

print('Part 1:', SquareCount)

# Part 2
trees = []
for y in range(len(text)):
    for x in range(len(text)):
        if text[y][x] == '#':
            trees += [(x, y)]

SquareCount = 0

for (x1, y1), (x2, y2,) in permutations(trees, 2):
    dx, dy = x2 - x1, y2 - y1

    if (x2 - dy, y2 + dx) in trees and (x1 - dy, y1 + dx) in trees:
        SquareCount += 1

print('Part 2:', SquareCount//4)