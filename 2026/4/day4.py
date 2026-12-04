from sys import stdin


def trylength(barcode: str, sz: int):
    seen: list[str | None] = [None] * sz
    for i, c in enumerate(barcode):
        idx = i % sz
        if c != "?":
            if seen[idx] and seen[idx] != c:
                return None
            seen[idx] = c
    return "".join(c or "r" for c in seen)


def mininst(barcode: str):
    for sz in range(1, len(barcode) + 1):
        if sln := trylength(barcode, sz):
            print("solution for", barcode, "is", sln)
            return sz
    raise ValueError(f"could not find solution for '{barcode}'")


total = 0
longcode = ""
for barcode in stdin.readlines():
    barcode = barcode.strip()
    longcode += barcode
    total += mininst(barcode)

print("part 1:", total)

print("part 2:", mininst(longcode))
