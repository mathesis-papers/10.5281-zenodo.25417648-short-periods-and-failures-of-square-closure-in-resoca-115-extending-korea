"""Exact return graphs for RESOCA 115 on the integer line. Python 3.9+."""
from collections import defaultdict
from math import lcm

# Table 1 in descending order from 111 to 000.
RULE = (0, 1, 1, 1, 0, 0, 1, 1)


def successors(a, b):
    n = len(b)
    # Each row lists the permitted c[t] for the centre column b.
    rows = []
    for t in range(n):
        target = b[t-1] ^ b[(t+1) % n]
        row = tuple(x for x in (0, 1)
                    if RULE[7 - 4*a[t] - 2*b[t] - x] == target)
        if not row:
            return
        rows.append(row)

    # At c[t], some right bit must be possible. Append c[0], c[1]
    # again to test this condition also at n-1 and at 0.
    for first in rows[0]:
        for second in rows[1]:
            stack = [(first, second)]
            while stack:
                w = stack.pop()
                i = len(w)
                for x in rows[i] if i < n else (w[i-n],):
                    if not (w[-1] and b[(i-1) % n]):
                        if w[-2] ^ x != 1-w[-1]:
                            continue
                    if i == n+1:
                        yield w[:n]
                    else:
                        stack.append(w + (x,))


def period(w):
    return next(i for i in range(1, len(w)+1) if w[i:] + w[:i] == w)


def returning(n):
    background = (0, 1, 0)*(n//3)
    z = (background, background)
    pred = defaultdict(list)
    seen, todo = {z}, [z]
    while todo:
        a, b = todo.pop()
        for c in successors(a, b):
            v = b, c
            pred[v].append((a, b))
            if v not in seen:
                seen.add(v)
                todo.append(v)
    back, todo = {z}, [z]
    while todo:
        for u in pred[todo.pop()]:
            if u not in back:
                back.add(u)
                todo.append(u)
    order = lcm(*(period(b) for a, b in back))
    print(n, len(seen), sum(map(len, pred.values())), len(back), order, flush=True)
    return back, order


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    counts = [3, 27, 3, 87, 18, 27, 3, 87, 39, 312, 3, 87]
    orders = [3, 6, 3, 12, 15, 6, 3, 12, 27, 30, 3, 12]
    print("n reachable edges returning L")
    sets = {}
    for n, size, order in zip(range(3, 37, 3), counts, orders):
        sets[n], actual = returning(n)
        assert (len(sets[n]), actual) == (size, order)
        k = n // order
        assert sets[n] == {(a*k, b*k) for a, b in sets[order]}
    B, U = (0, 1, 0), (1, 1, 1)
    assert sets[3] == {(B, B), (B, U), (U, B)}
    print("Least periods through 36:", [n for n, L in zip(sets, orders) if n == L])
