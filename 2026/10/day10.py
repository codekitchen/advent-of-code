import math
from dataclasses import dataclass
from heapq import heappop, heappush
from sys import stdin
from time import monotonic


@dataclass(frozen=True)
class P:
    x: int
    y: int

    def __add__(self, b):
        return P(self.x + b.x, self.y + b.y)

    def reverse(self):
        return P(-self.x, -self.y)

    def __lt__(self, other):
        return self.x + self.y < other.x + other.y


N = P(0, -1)
S = P(0, 1)
E = P(1, 0)
W = P(-1, 0)

NEIGHBORS = {N, S, E, W}


class Grid(dict[P, str]):
    def __missing__(self, _key):
        return "#"

    def width(self):
        return 1 + max(p.x for p in self)

    def height(self):
        return 1 + max(p.y for p in self)

    def copy(self):
        return Grid(self)


def parse(m: str) -> Grid:
    g = Grid()
    for y, line in enumerate(m.splitlines()):
        for x, c in enumerate(line):
            g[P(x, y)] = c
    return g


def part1(m: Grid) -> int:
    def solve_one(s: P, f: P):
        q = [(0, s)]
        visited = {s}
        while q:
            c, p = heappop(q)
            if p == f:
                return c
            visited.add(p)
            for n in NEIGHBORS:
                p2 = p + n
                if m[p2] != "#" and p2 not in visited:
                    heappush(q, (c + 1, p2))
        raise ValueError(f"no solution found for {s}: {f}")

    starts = [p for p in m if m[p] == "@"]
    goals = {}
    for s in starts:
        f = next(
            P(x, y)
            for x in range(m.width())
            for y in range(m.height())
            if x > s.x and m[P(x, y)] == "S"
        )
        goals[s] = f
    return sum(solve_one(s, f) for s, f in goals.items())


maze_strs = stdin.read().split("\n\n")
mazes = [parse(m) for m in maze_strs]
results = [part1(m) for m in mazes]
# part 1 example: 48384
print("part 1:", math.prod(results))


def part2(m: Grid) -> int:
    def move(p: P, n: P):
        p2 = p + n
        return p2 if m[p2] != "#" else p

    def calc_distances(s: P) -> dict[P, int]:
        seen = set()
        q = [(0, s)]
        distances = {}
        while q:
            c, p = heappop(q)
            if p in seen:
                continue
            seen.add(p)
            distances[p] = c
            for n in NEIGHBORS:
                p2 = p + n
                if m[p2] != "#" and p2 not in seen:
                    heappush(q, (c + 1, p2))
        return distances

    starts = tuple(p for p in m if m[p] == "@")
    goals: list[P] = []
    for s in starts:
        f = next(
            P(x, y)
            for x in range(m.width())
            for y in range(m.height())
            if x > s.x and m[P(x, y)] == "S"
        )
        goals.append(f)

    # pre-compute distance to goal for every valid position
    distances = {}
    for g in goals:
        distances.update(calc_distances(g))

    # A* with max current distance to goal as the lower-bound heuristic
    # q is (cost_plus_max_distance, cost, positions)
    q: list[tuple[int, int, tuple[P, ...]]] = [(0, 0, starts)]
    visited = {starts}
    last_print = 0
    while q:
        _, c, ps = heappop(q)
        solved = all(p == f for p, f in zip(ps, goals))
        now = monotonic()
        if solved or now - last_print >= 1.0:
            print(
                "\rq size", len(q), "visited", len(visited), "                ", end=""
            )
            last_print = now
            if len(q) > 2_000_000:
                raise ValueError("queue too large")
        if solved:
            print()
            return c
        for n in NEIGHBORS:
            p2s = tuple(move(p, n) for p in ps)
            if p2s not in visited:
                visited.add(p2s)
                heappush(
                    q,
                    (
                        c + 1 + max(distances[p] for p in p2s),
                        c + 1,
                        p2s,
                    ),
                )
    raise ValueError(f"no solution found for {s}: {f}")


results = [part2(m) for m in mazes]
# part 2 example: 11424
print("part 2:", math.prod(results))
