import heapq
import sys
from collections import deque
from functools import cache

rooms = {}
with open(sys.argv[1] if len(sys.argv) > 1 else "../input/12") as f:
    for room in f.read().split("\n\n\n"):
        label, rec, mun = room.split("\n\n")
        rooms[label[6]] = (
            {
                (x, y): char
                for y, line in enumerate(rec.splitlines())
                for x, char in enumerate(line)
            },
            {
                (x, y)
                for y, line in enumerate(mun.splitlines())
                for x, char in enumerate(line)
                if char == "."
            },
        )

size = max(rooms["T"][0])[0] + 1
sides = {
    "U": (size // 2, 0),
    "D": (size // 2, size - 1),
    "L": (0, size // 2),
    "R": (size - 1, size // 2),
}


@cache
def get_steps(start, end, recur=8, room="T"):
    visited = set()
    if recur == -1:
        queue = deque([(0, sides[start])])
        while queue:
            steps, (x, y) = queue.popleft()
            if (x, y) == sides[end]:
                return steps
            visited.add((x, y))
            for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                pos = (x + dx, y + dy)
                if pos not in visited and pos in rooms[room][1]:
                    queue.append((steps + 1, pos))
        return
    heap = [(0, sides[start], start)]
    while heap:
        steps, (x, y), side = heapq.heappop(heap)
        if ((x, y), side) in visited:
            continue
        if ((x, y), side) == (sides[end], end):
            return steps
        visited.add(((x, y), side))
        for new_side in sides:
            if new_side == side:
                continue
            inner_steps = get_steps(side, new_side, recur - 1, rooms[room][0][(x, y)])
            if inner_steps:
                heapq.heappush(heap, (steps + inner_steps, (x, y), new_side))

        (dx, dy), new_side = {
            "U": ((0, -1), "D"),
            "D": ((0, 1), "U"),
            "L": ((-1, 0), "R"),
            "R": ((1, 0), "L"),
        }[side]
        pos = (x + dx, y + dy)
        if pos in rooms[room][0]:
            heapq.heappush(heap, (steps + 1, pos, new_side))


print(get_steps("L", "R"))
