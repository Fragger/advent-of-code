import heapq
import sys
from collections import deque

with open(sys.argv[1] if len(sys.argv) > 1 else "../input/10") as f:
    regions = f.read().split("\n\n")

dirs = {(0, 1), (0, -1), (1, 0), (-1, 0)}
p1 = 1
p2 = 1
for region in regions:
    robots = {}
    shelters = {}
    paths = set()
    for y, line in enumerate(region.splitlines()):
        for x, char in enumerate(line):
            match char:
                case "@":
                    robots[(x, y)] = None
                    paths.add((x, y))
                case "S":
                    shelters[(x, y)] = {(x, y): 0}
                case ".":
                    paths.add((x, y))

    for shelter, sdist in shelters.items():
        queue = deque([(0, shelter)])
        while queue:
            dist, pos = queue.popleft()
            sdist[pos] = dist
            dist += 1
            if pos in robots:
                robots[pos] = shelter
            for move in dirs:
                newpos = (pos[0] + move[0], pos[1] + move[1])
                if newpos not in sdist and newpos in paths:
                    queue.append((dist, newpos))

    p1 *= sum(shelters[shelter][robot] for robot, shelter in robots.items())

    visited = {}
    heap = [(-1, 0, tuple(robots.keys()))]
    while heap:
        cost, inst, poss = heapq.heappop(heap)
        if cost - inst == 0:
            p2 *= inst
            break
        inst += 1
        for move in dirs:
            movedposs = tuple(
                newpos if newpos in shelters[shelter] else pos
                for newpos, pos, shelter in zip(
                    ((pos[0] + move[0], pos[1] + move[1]) for pos in poss),
                    poss,
                    robots.values(),
                )
            )
            if movedposs not in visited or inst < visited[movedposs]:
                visited[movedposs] = inst
                heapq.heappush(
                    heap,
                    (
                        inst
                        + max(
                            shelters[shelter][pos]
                            for shelter, pos in zip(robots.values(), movedposs)
                        ),
                        inst,
                        movedposs,
                    ),
                )

print(p1)
print(p2)
