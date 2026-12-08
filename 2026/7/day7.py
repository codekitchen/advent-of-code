import re
from sys import stdin

import z3

s = z3.Solver()
vars = {}


def getvars(nm: str):
    if nm not in vars:
        vars[nm] = (z3.Real(f"{nm}_x"), z3.Real(f"{nm}_y"))
    return vars[nm]


def isAt(s: z3.Solver, m: re.Match):
    tx, ty = getvars(m[1])
    s.add(tx == int(m[2]))
    s.add(ty == int(m[3]))


def isRelativeTo(s: z3.Solver, m: re.Match):
    tx, ty = getvars(m[1])
    fx, fy = getvars(m[4])
    s.add(fx + int(m[2]) == tx)
    s.add(fy + int(m[3]) == ty)


def isBetween(s: z3.Solver, m: re.Match):
    tx, ty = getvars(m[1])
    l1, l2 = sorted([m[2], m[3]])
    l1x, l1y = getvars(l1)
    l2x, l2y = getvars(l2)
    s.add(tx == (l1x + l2x) / 2)
    s.add(ty == (l1y + l2y) / 2)


parsers = [
    (
        re.compile(r"(\w+) is at (\d+),(\d+)"),
        isAt,
    ),
    (
        re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)"),
        isRelativeTo,
    ),
    (
        re.compile(r"(\w+) is between (\w+) and (\w+)"),
        isBetween,
    ),
]


for line in stdin.readlines():
    for rx, ctor in parsers:
        if md := rx.match(line):
            ctor(s, md)

print(s.check())
m = s.model()
print("part 1:", [m.evaluate(v) for v in getvars("SHOVEL")])
while s.check() == z3.sat:
    m = s.model()
    print("part 2:", [m.evaluate(v) for v in getvars("X")])
    xx, xy = getvars("X")
    s.add(z3.Or(xx != m[xx], xy != m[xy]))
