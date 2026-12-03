import sys
from itertools import combinations

with open(sys.argv[1] if len(sys.argv) > 1 else "../input/03") as f:
    grid = {
        complex(x, y)
        for y, line in enumerate(f)
        for x, char in enumerate(line)
        if char == "#"
    }

p1sum = 0
p2sum = 0
for a, b in combinations(grid, 2):
    if a.real == b.real:
        continue

    if a.real > b.real:
        a, b = b, a

    if a.imag >= b.imag:
        diff = b - a

        c = b - diff * 1j
        d = a - diff * 1j
        if c in grid and d in grid:
            if a.imag == b.imag:
                p1sum += 1
            p2sum += 1

print(p1sum)
print(p2sum)
