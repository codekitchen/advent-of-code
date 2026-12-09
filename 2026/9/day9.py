from dataclasses import dataclass
from enum import Enum
from sys import stdin


@dataclass(frozen=True)
class P:
    x: int
    y: int

    def __add__(self, b):
        return P(self.x + b.x, self.y + b.y)

    def reverse(self):
        return P(-self.x, -self.y)


N = P(0, -1)
S = P(0, 1)
E = P(1, 0)
W = P(-1, 0)

NEIGHBORS = {N, S, E, W}
CONNECTIONS: dict[str, set[P]] = {
    "|": {N, S},
    "-": {E, W},
    "F": {S, E},
    "7": {W, S},
    "L": {N, E},
    "J": {W, N},
    "#": set(),
}


def char_for_connections(conns: set[P]) -> str:
    for k, v in CONNECTIONS.items():
        if conns == v:
            return k
    raise KeyError(f"invalid conns for connections: {conns}")


class C(Enum):
    UNKNOWN = 0
    BLOCKED = 1
    CONNECTED = 2


class Grid(dict[P, str]):
    def __missing__(self, _key):
        return "#"

    def width(self):
        return 1 + max(p.x for p in self)

    def height(self):
        return 1 + max(p.y for p in self)

    def copy(self):
        return Grid(self)

    def connection(self, pos: P, dir: P) -> C:
        shape = self[pos]
        if shape in CONNECTIONS:
            return C.CONNECTED if dir in CONNECTIONS[shape] else C.BLOCKED
        return C.UNKNOWN

    def follow(self, pos: P, from_dir: P) -> P:
        while self[pos] != ".":
            conns = CONNECTIONS[self[pos]] - {from_dir}
            assert len(conns) == 1
            dir = next(iter(conns))
            pos = pos + dir
            from_dir = dir.reverse()
        return pos


grid = Grid()
for y, line in enumerate(stdin.readlines()):
    for x, c in enumerate(line.strip()):
        grid[P(x, y)] = c


def part1(grid: Grid):
    grid = grid.copy()
    q = [pos for pos in grid if grid[pos] == "."]
    while q:
        pos = q.pop()
        connections = {
            N: grid.connection(pos + N, S),
            S: grid.connection(pos + S, N),
            E: grid.connection(pos + E, W),
            W: grid.connection(pos + W, E),
        }
        # A: two connections into this pos determines shape
        connected = {c for c, v in connections.items() if v == C.CONNECTED}
        assert len(connected) <= 2
        if len(connected) == 2:
            grid[pos] = char_for_connections(connected)
        # B: two blockages determines shape
        blocked = {c for c, v in connections.items() if v == C.BLOCKED}
        assert len(blocked) <= 2
        if len(blocked) == 2:
            free_dirs = NEIGHBORS - blocked
            grid[pos] = char_for_connections(free_dirs)
        # enqueue neighbors if changed
        if grid[pos] != ".":
            for n in NEIGHBORS:
                if grid[pos + n] == ".":
                    q.append(pos + n)
    return grid


def part2(grid: Grid):
    grid = grid.copy()
    i = 0
    updated = -1
    while any(c == "." for c in grid.values()):
        i += 1
        print(
            "\rround",
            i,
            "updated",
            updated,
            "left",
            sum(1 for c in grid.values() if c == "."),
        )
        if updated == 0:
            print_grid(grid)
            raise ValueError("failed to solve")
        updated = 0
        for y in range(grid.height()):
            for x in range(grid.width()):
                pos = P(x, y)
                if grid[pos] != ".":
                    continue
                connections = {
                    N: grid.connection(pos + N, S),
                    S: grid.connection(pos + S, N),
                    E: grid.connection(pos + E, W),
                    W: grid.connection(pos + W, E),
                }
                connected = {c for c, v in connections.items() if v == C.CONNECTED}
                assert len(connected) <= 2
                blocked = {c for c, v in connections.items() if v == C.BLOCKED}
                assert len(blocked) <= 2
                # C: reject unknowns reachable via connected wire loop
                # (done first so that B picks up the new blocked dir)
                if len(connected) == 1 and len(blocked) < 2:
                    # follow that connection to its other end
                    dir = next(iter(connected))
                    ending = grid.follow(pos + dir, dir.reverse())
                    for n in NEIGHBORS:
                        if pos + n == ending:
                            blocked.add(n)
                # A: two connections into this pos determines shape
                if len(connected) == 2:
                    updated += 1
                    grid[pos] = char_for_connections(connected)
                # B: two blockages determines shape
                elif len(blocked) == 2:
                    updated += 1
                    free_dirs = NEIGHBORS - blocked
                    grid[pos] = char_for_connections(free_dirs)

    return grid


ASCII = "-|F7LJ"
UNI = "─│┌┐└┘"
PRETTY = str.maketrans(ASCII, UNI)


def print_grid(grid: Grid):
    for y in range(grid.height()):
        print("".join(grid[P(x, y)] for x in range(grid.width())).translate(PRETTY))


PRINT_TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def grid_print_time(grid: Grid):
    total = 0
    for y in range(grid.height()):
        for x in range(grid.width()):
            c = grid[P(x, y)]
            total += PRINT_TIMES.get(c, 0) * (1 + y + 1000 * x)
    return total


grid = part1(grid)
print_grid(grid)
print()
print("part 1:", grid_print_time(grid))
print()

grid = part2(grid)
print_grid(grid)
print()
print("part 2:", grid_print_time(grid))
print()
