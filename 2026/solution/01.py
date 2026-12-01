import sys
from collections import Counter
from math import prod

with open(sys.argv[1] if len(sys.argv) > 1 else "../input/01") as f:
    container_ids = map(int, f.read().split())

common_ids = [id for id, _ in Counter(container_ids).most_common()]

print(prod(common_ids[:3]))
print(prod(common_ids[-3:]))
