import sys
from itertools import combinations

with open(sys.argv[1] if len(sys.argv) > 1 else "../input/03") as f:
    grid = {
        (x, y) for y, line in enumerate(f) for x, char in enumerate(line) if char == "#"
    }

p1sum = 0
p2sum = 0
for ab in combinations(grid, 2):
    (ax, ay), (bx, by) = sorted(ab)

    if ax == bx:
        continue

    if ay >= by:
        dx = bx - ax
        dy = by - ay

        c = ax - dy, ay + dx
        d = bx - dy, by + dx
        if c in grid and d in grid:
            if ay == by:
                p1sum += 1
            p2sum += 1

print(p1sum)
print(p2sum)
