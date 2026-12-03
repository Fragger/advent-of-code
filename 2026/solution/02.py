import sys
from collections import Counter

waypoints = "roygbv"


def run_prog(prog):
    pos = 0
    dist = 0
    for waypoint in prog:
        nextpos = waypoints.index(waypoint)
        if pos >= nextpos:
            dist += 6
        dist += nextpos - pos
        pos = nextpos
    return dist


with open(sys.argv[1] if len(sys.argv) > 1 else "../input/02") as f:
    prog = f.read().strip()

print(run_prog(prog))

progcount = Counter(prog)
p2prog = ""
for move in waypoints[0] + waypoints[-1:-6:-1]:
    p2prog += move * progcount[move]
print(run_prog(p2prog))
