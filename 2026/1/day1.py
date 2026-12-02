import math
from collections import defaultdict
from sys import stdin

counts = defaultdict[int, int](lambda: 0)
for line in stdin.readlines():
    counts[int(line.strip())] += 1

ranking = sorted(counts, key=lambda a: counts[a], reverse=True)
print("top 3:", ranking[:3])
print(math.prod(ranking[:3]))
print("bottom 3:", ranking[-3:])
print(math.prod(ranking[-3:]))
