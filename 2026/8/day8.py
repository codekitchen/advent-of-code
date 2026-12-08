from sys import stdin

seed = stdin.readline().strip().split()[-1]
pw_start = int(stdin.readline().strip().split()[-1]) - 1
pw_len = int(stdin.readline().strip().split()[-1])


def sn(n: int):
    return n * (1 + n) // 2


# step 1 writes bytes 1:2
# step 2 writes bytes 2:4
# step 3 writes bytes 4:7
# step 4 writes bytes 7:11
# step 5 writes bytes 11:16
# step 6 writes bytes 16:22
# step 7 writes bytes 22:29
# step N writes bytes sn(N-1)+1:+N


def step_for_bytes(seed_len: int, bstart: int, bend: int):
    step = 1
    tlen = seed_len
    while True:
        if tlen + step >= bstart:
            if tlen + step < bend:
                raise ValueError("cannot handle split start/end")
            return step
        tlen += step
        step += 1


def getpw(seed: str, pw_start: int, pw_len: int):
    pw_step = step_for_bytes(len(seed), pw_start, pw_start + pw_len)
    req_front_len = pw_step + pw_step
    text = seed
    step = 1
    # generate enough text to cover what would be copied on pw_step
    # for part2 this is about 28MB
    while len(text) < req_front_len:
        slice = text[step - 1 : step + step - 1]
        text = text + "".join(reversed(slice))
        step += 1
    print("pw_step:", pw_step)
    pw_slice = "".join(reversed(text[pw_step - 1 : pw_step + pw_step - 1]))
    step_first_byte = sn(pw_step - 1) + 1
    print("step_first_byte:", step_first_byte)
    pw_pos = pw_start - step_first_byte - len(seed) + 1
    return pw_slice[pw_pos : pw_pos + pw_len]


print("part 1:", getpw(seed, pw_start, pw_len))

pw_start += 100000000000000
print("part 2:", getpw(seed, pw_start, pw_len))
