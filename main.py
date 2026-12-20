from os import listdir

PAIR = tuple(tuple(chr(97 + i) + str(c) for c in range(32)) for i in range(26))
DOUBLES = tuple(bytes((c, c)) for c in range(97, 123))


def encode(s):
    n = len(s)
    if n > 800000:
        from itertools import groupby

        return "".join(
            PAIR[k - 97][c] if (c := len(list(g))) < 32 else chr(k) + str(c)
            for k, g in groupby(s)
        )
    if n > 20000 and not any(d in s[:8192] for d in DOUBLES):
        if not any(d in s for d in DOUBLES):
            out = bytearray(b"1" * (2 * n))
            out[0::2] = s
            return out.decode()
    out = []
    append = out.append
    pair = PAIR
    prev = s[0]
    c = 1
    for ch in s[1:]:
        if ch == prev:
            c += 1
        else:
            append(pair[prev - 97][c] if c < 32 else chr(prev) + str(c))
            prev = ch
            c = 1
    append(pair[prev - 97][c] if c < 32 else chr(prev) + str(c))
    return "".join(out)


name = listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()
if data.endswith(b"\n"):
    data = data[:-1]
    if data.endswith(b"\r"):
        data = data[:-1]
result = encode(data) if data else ""
with open("/output/" + name.rsplit(".", 1)[0] + ".out", "w") as f:
    f.write(result)
