from collections import Counter
import math

with open('1.txt', mode='r') as f:
    ids = f.read().split('\n')

# == Part 1 ==========
print(f'Part 1: {math.prod(int(id) for id, _ in Counter(ids).most_common(3))}')

# == Part 2 ==========
print(f'Part 2: {math.prod(int(id) for id, _ in Counter(ids).most_common()[-3:])}')