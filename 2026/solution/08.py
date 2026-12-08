import sys
from math import ceil

with open(sys.argv[1] if len(sys.argv) > 1 else "../input/08") as f:
    seed, p1start, length = (line.split(": ")[1] for line in f.read().splitlines())

p1start = int(p1start)
length = int(length)

seedlen = len(seed)


def get_char(n):
    if n <= seedlen:
        return seed[n - 1]
    step = ceil(
        ((8 * (n - seedlen) + 1) ** 0.5 - 1) / 2
    )  # Quadratic inverse triangular number
    prevsize = int(((step - 1) * (step)) / 2)  # Triangular number
    endstep = step * 2 - 1
    posinstep = n - (seedlen + prevsize) - 1
    return get_char(endstep - posinstep)


p2start = p1start + 100000000000000
print("".join(map(get_char, range(p1start, p1start + length))))
print("".join(map(get_char, range(p2start, p2start + length))))
