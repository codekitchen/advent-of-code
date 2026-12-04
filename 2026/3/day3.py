from sys import stdin

grid = {
    (x, y)
    for y, line in enumerate(stdin.readlines())
    for x, char in enumerate(line)
    if char == "#"
}
maxx = max(x for (x, _) in grid)
maxy = max(y for (_, y) in grid)

total = 0
for x, y in grid:
    for x2 in range(x + 1, maxx + 1):
        if (x2, y) in grid:
            y2 = y + (x2 - x)
            if (x, y2) in grid and (x2, y2) in grid:
                total += 1
print("part 1:", total)

total = 0
for x, y in grid:
    for x2 in range(x + 1, maxx + 1):
        for y2 in range(y, maxy + 1):
            dx = x2 - x
            dy = y2 - y
            if (
                (x2, y2) in grid
                and (x - dy, y + dx) in grid
                and (x2 - dy, y2 + dx) in grid
            ):
                total += 1
print("part 2:", total)
