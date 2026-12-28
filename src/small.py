"""Small-graph tools for check.py: graphs up to isomorphism, edge-disjoint triangle packings (every
packing that is used is checked in `certified`), and exact covers.  Standard library only."""
import sys
import time
from itertools import combinations, permutations

LIMIT = 900.0
START = time.time()


def fail(msg):
    print("FAILED:", msg)
    sys.exit(1)


def graphs(n):
    """All graphs on n vertices up to isomorphism, as adjacency bit masks, by adding a vertex."""
    level = {(): ()}
    for m in range(n):
        new = {}
        for g in level.values():
            for s in range(1 << m):
                a = [g[i] | ((s >> i & 1) << m) for i in range(m)] + [s]
                new.setdefault(canon(a), tuple(a))
        level = new
    return list(level.values())


def canon(a):
    """Least code over the orders that respect a refined colouring."""
    n = len(a)
    c = [bin(v).count('1') for v in a]
    while True:
        k = [(c[i], tuple(sorted(c[j] for j in range(n) if a[i] >> j & 1))) for i in range(n)]
        r = {v: i for i, v in enumerate(sorted(set(k)))}
        d = [r[v] for v in k]
        if len(set(d)) == len(set(c)):
            break
        c = d
    cells = [[i for i in range(n) if d[i] == v] for v in sorted(set(d))]
    best = None

    def rec(i, order):
        nonlocal best
        if i == len(cells):
            code = tuple(sum((a[u] >> v & 1) << j for j, v in enumerate(order[:t]))
                         for t, u in enumerate(order))
            if best is None or code < best:
                best = code
            return
        for p in permutations(cells[i]):
            rec(i + 1, order + list(p))
    rec(0, [])
    return tuple(sorted(d)), best


def e(a):
    return sum(bin(v).count('1') for v in a) // 2


def join(*gs):
    n = sum(map(len, gs))
    out, s = [], 0
    for g in gs:
        own = ((1 << len(g)) - 1) << s
        out += [(v << s) | (((1 << n) - 1) & ~own) for v in g]
        s += len(g)
    return tuple(out)


def union(*gs):
    out, s = [], 0
    for g in gs:
        out += [v << s for v in g]
        s += len(g)
    return tuple(out)


def packing(a, target, rng):
    """Looks for `target` edge-disjoint triangles.  Returns a list, or None after an exhaustive search
    has shown that there is none."""
    n = len(a)
    if target <= 0:
        return []
    tri = [(i, j, k) for i, j, k in combinations(range(n), 3)
           if a[i] >> j & 1 and a[i] >> k & 1 and a[j] >> k & 1]
    for _ in range(60):
        b = list(a)
        got = []
        rng.shuffle(tri)
        for i, j, k in tri:
            if b[i] >> j & 1 and b[i] >> k & 1 and b[j] >> k & 1:
                got.append((i, j, k))
                for u, v in ((i, j), (i, k), (j, k)):
                    b[u] &= ~(1 << v)
                    b[v] &= ~(1 << u)
        # one-for-two exchanges
        better = True
        while better and len(got) < target:
            better = False
            for t in list(got):
                c = list(b)
                for u, v in combinations(t, 2):
                    c[u] |= 1 << v
                    c[v] |= 1 << u
                cand = [s for s in tri if all(c[u] >> v & 1 for u, v in combinations(s, 2)) and s != t]
                for s1, s2 in combinations(cand, 2):
                    if len(set(s1) & set(s2)) < 2:
                        got.remove(t)
                        got += [s1, s2]
                        b = c
                        for s in (s1, s2):
                            for u, v in combinations(s, 2):
                                b[u] &= ~(1 << v)
                                b[v] &= ~(1 << u)
                        better = True
                        break
                if better:
                    break
        if len(got) >= target:
            return got
    return exact(a, target)


def exact(a, target):
    """Exhaustive search with the bound sum floor(deg/2)/3."""
    n = len(a)

    def rec(b, left):
        if left == 0:
            return []
        if time.time() - START > LIMIT:
            fail("time limit in the exhaustive search")
        if sum(bin(v).count('1') // 2 for v in b) // 3 < left:
            return None
        best = None
        for i in range(n):
            for j in range(i + 1, n):
                if b[i] >> j & 1:
                    c = bin(b[i] & b[j]).count('1')
                    if c and (best is None or c < best[0]):
                        best = (c, i, j)
        if best is None:
            return None
        _, i, j = best
        for k in range(n):
            if b[i] >> k & 1 and b[j] >> k & 1:
                c = list(b)
                for u, v in ((i, j), (i, k), (j, k)):
                    c[u] &= ~(1 << v)
                    c[v] &= ~(1 << u)
                r = rec(c, left - 1)
                if r is not None:
                    return [(i, j, k)] + r
        c = list(b)
        c[i] &= ~(1 << j)
        c[j] &= ~(1 << i)
        return rec(c, left)
    return rec(list(a), target)


def certified(a, target, rng):
    p = packing(a, target, rng)
    if p is None:
        return False
    used = set()
    for t in p:
        for u, v in combinations(sorted(t), 2):
            if not a[u] >> v & 1 or (u, v) in used:
                fail("bad packing")
            used.add((u, v))
    return len(p) >= target


def bipartization(a):
    n = len(a)
    if n == 0:
        return 0
    best = e(a)
    for s in range(1 << (n - 1)):
        t = ((1 << n) - 1) & ~s
        best = min(best, sum(bin(a[i] & (s if s >> i & 1 else t)).count('1') for i in range(n)) // 2)
    return best


def hit(a, bound):
    """Least number of edges meeting all triangles, or `bound` if it is not smaller."""
    if bound <= 0:
        return bound
    for i in range(len(a)):
        for j in range(i):
            if a[i] >> j & 1 and a[i] & a[j]:
                k = (a[i] & a[j]).bit_length() - 1
                for u, v in ((i, j), (i, k), (j, k)):
                    c = list(a)
                    c[u] &= ~(1 << v)
                    c[v] &= ~(1 << u)
                    bound = min(bound, 1 + hit(c, bound - 1))
                return bound
    return 0


def tau_apex(f, y):
    """tau(F v I_y), exactly: the y twins can be treated alike, so it is the least value over
    P of y|P| + e(F - P) + (least number of edges meeting the triangles left in F)."""
    n = len(f)
    best = None
    for s in range(1 << n):
        t = ((1 << n) - 1) & ~s
        b = [f[i] & ~t if t >> i & 1 else f[i] for i in range(n)]
        cost = y * bin(s).count('1') + e(f) - e(b)
        if best is None or cost < best:
            best = min(cost + hit(b, best - cost if best is not None else 10 ** 9),
                       best if best is not None else 10 ** 9)
    return best
