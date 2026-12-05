from collections.abc import Callable
from heapq import heappop, heappush

type Button = Callable[[str], str]

ExampleButtons: list[Button] = [
    lambda s: s + "9",
    lambda s: str(int(s) * 9),
    lambda s: str(int(s) // 2),
    lambda s: s.replace("1", "9"),
    lambda s: oct(int(s))[2:],
    lambda s: s[:-1],
]

FullButtons: list[Button] = [
    lambda s: str(int(s) * 7),
    lambda s: str(int(s) * 5),
    lambda s: s[:-1],
    lambda s: s.replace("1", "9"),
    lambda s: s.replace("0", "2"),
    lambda s: s + "9",
    lambda s: s + "7",
    lambda s: oct(int(s))[2:],
    lambda s: str(int(s) // 2),
]
buttons = FullButtons

seen: set[str] = set()
q = [(0, "0")]

while q:
    npresses, cur = heappop(q)
    if cur in seen:
        continue
    seen.add(cur)
    if npresses >= 3:
        continue
    for button in buttons:
        nxt = button(cur)
        nxt = str(int(nxt or "0"))
        heappush(q, (npresses + 1, nxt))

print(len(seen), ":", seen)
total = sum(int(s) for s in seen)
print("part 1:", total)


seen: set[str] = set()
q = [(0, "0")]

while q:
    npresses, cur = heappop(q)
    if cur in seen:
        continue
    seen.add(cur)
    for button in buttons:
        nxt = button(cur)
        nxt = str(int(nxt or "0"))
        if len(nxt) > 4:
            continue
        heappush(q, (npresses + 1, nxt))

print(len(seen), ":", seen)
total = sum(int(s) for s in seen)
print("part 2:", total)
