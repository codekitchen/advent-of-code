from sys import stdin

mapping = {c: i for i, c in enumerate("roygbv")}
N = len(mapping)
instructions = [mapping[c] for c in stdin.read().strip()]

pos = 0
total = 0
for i in instructions:
    steps = ((i - pos % N) + N) % N
    if steps == 0:
        steps = N
    total += steps
    pos = i
print("part 1:", total)

total = 0
last = 0
total = 6 * instructions.count(0)
for n in range(N - 1, 0, -1):
    count = instructions.count(n)
    if count > 0:
        total += ((n - last % N) + N) % N
        total += 6 * (count - 1)
        last = n
print("part 2:", total)
