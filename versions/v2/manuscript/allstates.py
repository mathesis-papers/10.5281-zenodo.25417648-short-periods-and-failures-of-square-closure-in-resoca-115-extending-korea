"""Two-sided column graphs for arbitrary configurations of RESOCA 115."""
from itertools import product
from collections import defaultdict
from math import lcm


def pairs(n):
    # Letters (a_t,b_t) are encoded by 2*a_t+b_t.
    follow = defaultdict(list)
    for i, j, k in product(range(4), repeat=3):
        a, b = divmod(j, 2)
        x, y = divmod(i ^ k, 2)
        if (x == 1-a or (a and not b)) and (y == 1-b or (a and b)):
            follow[i, j].append(k)

    def extend(w):
        if len(w) == n+2:
            yield tuple(sum(((x >> j) & 1) << t for t, x in enumerate(w[:n]))
                        for j in (1, 0))
            return
        for x in follow[w[-2], w[-1]]:
            if len(w) < n or x == w[len(w)-n]:
                yield from extend(w+(x,))

    for i in range(4):
        for j in range(4):
            if n > 1 or i == j:
                yield from extend((i, j))


def core(n):
    mask = (1 << n)-1

    def diff(b):
        return (((b << 1) & mask) | (b >> (n-1))) ^ (
            (b >> 1) | ((b & 1) << (n-1)))

    V = set(pairs(n))
    sizes = [len(V)]
    while True:
        right = defaultdict(list)
        for b, c in V:
            right[b].append(c)
        sources, targets = set(), set()
        for a, b in V:
            required = diff(b) & b
            for c in right[b]:
                if a & b & ~c == required:
                    sources.add((a, b))
                    targets.add((b, c))
        U = sources & targets
        if V == U:
            break
        V = U
        sizes.append(len(V))

    def period(x):
        return next(k for k in range(1, n+1)
                    if (x >> k | ((x << (n-k)) & mask)) == x)

    bound = lcm(*(period(x) for a, b in V for x in (a, b)))
    print(n, sizes, bound, flush=True)
    return bound


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    expected = {3: 3, 6: 6, 9: 3, 12: 12, 15: 15, 18: 6, 21: 3, 24: 12}
    for n in range(1, 25):
        assert core(n) == expected.get(n, 1)
