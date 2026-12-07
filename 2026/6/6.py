from collections import defaultdict
from sys import stdin

type Grid = dict[tuple[int, int], str]


def gridify(conns: dict[str, list[str]], start: str, xfirst: bool) -> Grid:
    grid = {(0, 0): start}
    if xfirst:
        grid[(1, 0)] = conns[start][0]
    else:
        grid[(1, 0)] = conns[start][1]
    prev = start
    x = 1
    y = 0
    # walk around the perimeter one side at a time, and fill that in first
    walks = [
        lambda: (x + 1, y),
        lambda: (x, y + 1),
        lambda: (x - 1, y),
        lambda: (x, y - 1),
    ]
    cur_walk = 0
    while True:
        nxt = next(c for c in conns[grid[(x, y)]] if c != prev and len(conns[c]) <= 3)
        prev = grid[(x, y)]
        x, y = walks[cur_walk]()
        grid[(x, y)] = nxt
        if len(conns[grid[(x, y)]]) <= 2:
            cur_walk += 1
            if cur_walk == len(walks):
                break

    # now, fill in the middle using the filled-in perimeter as reference
    maxidx = max(x for x, _ in grid)
    for x in range(1, maxidx):
        for y in range(1, maxidx):
            ids1 = conns[grid[(x - 1, y)]]
            ids2 = conns[grid[(x, y - 1)]]
            id = next(i for i in ids1 if i in ids2 and i not in grid.values())
            grid[(x, y)] = id

    return grid


conns: dict[str, list[str]] = defaultdict(list)
for line in stdin.readlines():
    a, bs = line.strip().split("-")
    for b in bs.split(","):
        conns[a].append(b)
        conns[b].append(a)

corners = [k for k, v in conns.items() if len(v) == 2]
grid = gridify(conns, corners[0], True)
square_size = 1 + max(x for x, _ in grid)
print("square size", square_size)
assert square_size % 2 == 1
middle_coord = (square_size - 1) // 2
print("part 1:", grid[middle_coord, middle_coord])

# just brute force it, there's only 8 possible orientations
for corner in corners:
    for xfirst in [True, False]:
        grid = gridify(conns, corner, xfirst)
        id1 = next((x, y) for x, y in grid if grid[(x, y)] == "1")
        id2 = next((x, y) for x, y in grid if grid[(x, y)] == "2")
        id3 = next((x, y) for x, y in grid if grid[(x, y)] == "3")
        id2026 = next((x, y) for x, y in grid if grid[(x, y)] == "2026")
        if (
            id2[0] - id1[0] == -18
            and id2[1] - id1[1] == 29
            and id3[0] - id1[0] == 9
            and id3[1] - id1[1] == 5
        ):
            print("part2:", id2026[0] - id1[0] + 47, id2026[1] - id1[1] + 30)
