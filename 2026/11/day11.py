import re
from dataclasses import dataclass
from sys import stdin
from typing import Literal


@dataclass(frozen=True)
class I:
    op: Literal["+", "-"]
    amt: int
    cond: tuple[Literal["<", ">"] | None, int]

    RX = re.compile(
        r"acc = (acc|[-+0-9]+) ([-+]) (acc|[-+0-9]+)( if acc ([<>]) ([-+0-9]+))?"
    )

    @staticmethod
    def parse(line: str):
        m = I.RX.fullmatch(line.strip())
        assert m, line
        op = m[2]
        amt = int(m[3] if op == "+" else m[1])
        cond = (None, 0)
        if m[5]:
            cond = (m[5], int(m[6]))
        return I(op, amt, cond)  # pyright: ignore[reportArgumentType]


INSTRS = [I.parse(l) for l in stdin.readlines()]


def part1():
    r = 2026
    for i in INSTRS:
        if i.cond[0] == "<" and r >= i.cond[1] or i.cond[0] == ">" and r <= i.cond[1]:
            continue
        if i.op == "+":
            r = i.amt + r
        else:
            r = i.amt - r
    return r


# part 1 example: 3545
print("part 1:", part1())


# acc = acc + 48 if acc < 460
# acc = 1538 - acc
# acc = 2109 - acc if acc > 1055
# acc = acc + 513
# acc = acc + -8 if acc > 1554
# acc = 3937 - acc
# acc = 4773 - acc if acc > 2385
#   acc = 2380
#   acc = 2384
#   acc = 2383
# acc = acc + 1 if acc > 2380
#   acc = 2385
#   acc = 2384
#   acc = 2380
#   acc = 2381
# acc = 4765 - acc if acc < 2382
#   acc = 2385
#   acc = 2384
# acc = acc + -1 if acc < 2384
#   acc = 2385
#   acc == 4769 - X = 2385 == 4769 - 2385 == 2384
# acc = 4769 - acc if acc < 2385
#   acc = 2385
# acc = acc + -359
#   acc = 2026
# The sets of accs are too large, so
# I think I need to work with ranges of numbers rather than individual ones.
# The full data set generates a lot of large contiguous ranges.
# I'll have to be careful to split ranges when a conditional boundary intersects one
# And combine ranges when possible.


def part2():
    ranges = [range(2026, 2026 + 1)]
    for idx, i in enumerate(reversed(INSTRS)):
        nxt: list[range] = []
        for r in ranges:
            # print(idx, r, i)
            # copy unmodified any portion of the range that fails the conditional
            if i.cond[0] == "<":
                nxt.append(range(max(i.cond[1], r.start), r.stop))
            if i.cond[0] == ">":
                nxt.append(range(r.start, min(i.cond[1] + 1, r.stop)))
            # apply the inverse of the op to the range
            if i.op == "+":
                r2 = range(r.start - i.amt, r.stop - i.amt)
            else:
                r2 = range(i.amt - (r.stop - 1), i.amt - r.start + 1)
            # only pass through the portion of the new range that passes the conditional
            if i.cond[0] == "<":
                r2 = range(r2.start, min(r2.stop, i.cond[1]))
            if i.cond[0] == ">":
                r2 = range(max(r2.start, i.cond[1] + 1), r2.stop)
            nxt.append(r2)
        # drop empty ranges and merge contiguous ranges
        ranges = merge_ranges([r for r in nxt if r])
        # print(f"{len(INSTRS) - idx:03} : {len(accs):12,} : {sum(len(r) for r in accs):15,}")
    return sum(len(r) for r in ranges)


def merge_ranges(rs: list[range]) -> list[range]:
    rs = sorted(rs, key=lambda r: r.start)
    ret = [rs[0]]
    for r in rs:
        if r.start <= ret[-1].stop:
            ret[-1] = range(ret[-1].start, max(ret[-1].stop, r.stop))
        else:
            ret.append(r)
    return ret


print("part 2:", part2())
