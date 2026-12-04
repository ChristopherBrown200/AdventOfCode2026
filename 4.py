from itertools import product

with open('4.txt', mode='r') as f:
    barcodes = f.read().strip().split('\n')

def solveCode(code):
    colors = set(code)
    if '?' in colors: colors.remove('?')

    if len(colors) <= 1: return 1

    for l in range(len(colors), len(code)):
        canidate = ['?'] * l
        for i in range(len(code)):
            if code[i] == '?': continue

            if canidate[i%l] == '?':
                canidate[i%l] = code[i]
            elif code[i] != canidate[i%l]:
                break
        else: return l
    return len(code)

# Part 1
print('Part 1:', sum(solveCode(code) for code in barcodes))

# Part 2
print('Part 2:', solveCode(''.join(barcodes)))