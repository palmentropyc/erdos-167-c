"""Tests of PROOF.md on small graphs; the proof does not depend on them.
 (A) Theorem A: e(Y) + tau(F v I_y) <= 2 nu(F v Y) for triangle-free F and |Y| <= |F|:
     all F with at most NA vertices and all Y with at most min(|F|, 6) vertices, and for larger Y the
     graphs K_y and K_{a,b}.  Also the two bounds (2) and (3) of the proof, with maximal y-edge-colourable
     subgraphs found by a greedy search, and the final inequality for all y <= 400 and all averages k/q.
 (B) Theorem B: 2 nu(G) >= sum of e(W_i) for G = H[W_1,...,W_h], H triangle-free, |W_i| <= |N_i|.
     All H with 2..5 vertices without isolated vertices, all sizes with total <= NB, all choices of
     modules, or 400 random ones when there are more; and tau(G) <= 2 nu(G) when larger modules are
     allowed (they are good, since they have at most 7 vertices), with total <= NB - 1.
 (C) Theorem C: K_4 and the 3-edge star etc.: all H on at most 4 vertices with the leftover condition,
     modules with 2 vertices; and random modules with 3 vertices.
 (D) Theorem D: e(F) + e(Y) <= 2 nu(F v Y) for all F with at most ND vertices and all Y with at most 6
     vertices that satisfy its condition; and the final inequality of its proof for all y <= f <= 60.
Usage: check.py NA NB ND"""
import os
import sys
import random
from fractions import Fraction
from itertools import combinations, product
sys.stdout.reconfigure(line_buffering=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from small import graphs, e, join, certified, exact, hit, tau_apex, canon, fail


def tfree(a):
    return all(not (a[i] >> j & 1 and a[i] & a[j]) for i in range(len(a)) for j in range(i))


def induct_tfree(n):
    """All triangle-free graphs on n vertices up to isomorphism."""
    level = {(): ()}
    for m in range(n):
        new = {}
        for g in level.values():
            for s in range(1 << m):
                if any(s >> i & 1 and g[i] & s for i in range(m)):
                    continue
                a = [g[i] | ((s >> i & 1) << m) for i in range(m)] + [s]
                new.setdefault(canon(a), tuple(a))
        level = new
    return list(level.values())


def clique(n):
    return tuple(((1 << n) - 1) & ~(1 << i) for i in range(n))


def bip(a, b):
    return tuple([((1 << b) - 1) << a] * a + [(1 << a) - 1] * b)


def substitute(h, W):
    off, n = [], 0
    for w in W:
        off.append(n)
        n += len(w)
    out = []
    for i, w in enumerate(W):
        nb = 0
        for j in range(len(W)):
            if h[i] >> j & 1:
                nb |= ((1 << len(W[j])) - 1) << off[j]
        out += [(v << off[i]) | nb for v in w]
    return tuple(out)


def maximal_colourable(f, y, rng):
    """A y-edge-colourable subgraph M that is maximal: no further edge can be added keeping the
    subgraph y-edge-colourable (tested exactly by backtracking; small graphs only)."""
    n = len(f)
    E = [(i, j) for i in range(n) for j in range(i) if f[i] >> j & 1]
    rng.shuffle(E)

    def colourable(M):
        used = [0] * n

        def rec(k, top):
            if k == len(M):
                return True
            u, v = M[k]
            free = ~(used[u] | used[v])
            for c in range(min(y, top + 1)):
                if free >> c & 1:
                    used[u] |= 1 << c
                    used[v] |= 1 << c
                    if rec(k + 1, max(top, c + 1)):
                        return True
                    used[u] &= ~(1 << c)
                    used[v] &= ~(1 << c)
            return False
        d = [0] * n
        for u, v in M:
            d[u] += 1
            d[v] += 1
        return max(d, default=0) <= y and rec(0, 0)
    M = []
    for x in E:
        if colourable(M + [x]):
            M.append(x)
    return M


def part_A(NA, rng):
    small = {n: graphs(n) for n in range(0, 7)}
    TF = {n: induct_tfree(n) for n in range(1, NA + 1)}
    known = [0, 1, 2, 3, 7, 14, 38, 107, 410, 1897]
    if any(len(TF[n]) != known[n] for n in TF):
        fail("number of triangle-free graphs")
    cnt = bounds = 0
    for n in TF:
        for f in TF[n]:
            for y in range(0, n + 1):
                t = tau_apex(f, y)
                Ys = small[y] if y <= 6 else [clique(y)] + [bip(a, y - a) for a in range(1, y // 2 + 1)]
                for h in Ys:
                    if not certified(join(f, h), (e(h) + t + 1) // 2, rng):
                        fail("Theorem A: %s %s" % (f, h))
                    cnt += 1
                if y >= 1 and n <= 7:
                    M = maximal_colourable(f, y, rng)
                    d = [0] * n
                    for u, v in M:
                        d[u] += 1
                        d[v] += 1
                    Q = [v for v in range(n) if d[v] < y]
                    S = sum(d[v] for v in Q)
                    mask = sum(1 << v for v in Q)
                    if any(bin(f[v] & mask).count('1') > d[v] for v in Q):
                        fail("Puleo's theorem")
                    if 2 * (2 * len(M) - t) < S:
                        fail("bound (2)")
                    if max(bin(v).count('1') for v in f) >= y and 2 * len(M) - t < S - y * (len(Q) - y):
                        fail("bound (3)")
                    bounds += 1
    print("(A) %d pairs (F, Y), F triangle-free with at most %d vertices: no violation; bounds (2), (3) "
          "hold in %d cases" % (cnt, NA, bounds))
    c = 0
    for y in range(2, 401):
        for q in (1, 2, 3, 7, y):
            for k in range(q, q * y + 1, 1 if q < 8 else 5):
                a = Fraction(k, q)
                if y * y * (y - a) / (y + a) + a * a - a < Fraction(y * (y - 1), 2):
                    fail("final inequality y=%d a=%s" % (y, a))
                c += 1
    print("(A) final inequality: %d pairs (y, average), no violation" % c)
    # control: |Y| <= |F| is needed
    h = bip(3, 3)
    if certified(join((0,), h), 5, rng):
        fail("control A")
    print("control: K_1 with Y = K_{3,3} (|Y| > |F|) violates the inequality: 9 > 2*3")


def multichoice(sizes, pool):
    return product(*[pool[s] for s in sizes])


def part_B(NB, rng):
    pool = {n: graphs(n) for n in range(1, 8)}
    cnt = big = 0
    for h in range(2, 6):
        for H in induct_tfree(h):
            if min(bin(v).count('1') for v in H) == 0:
                continue
            for sizes in product(range(1, NB - h + 2), repeat=h):
                if sum(sizes) > NB or max(sizes) > 7:
                    continue
                N = [sum(sizes[j] for j in range(h) if H[i] >> j & 1) for i in range(h)]
                ok = all(sizes[i] <= N[i] for i in range(h))
                combos = list(multichoice(sizes, pool)) if not ok or sum(sizes) <= NB else []
                if len(combos) > 400:
                    combos = [tuple(rng.choice(pool[s]) for s in sizes) for _ in range(400)]
                for W in combos:
                    G = substitute(H, W)
                    if ok:
                        need = sum(e(w) for w in W)
                        if hit(G, need + 1) > need:
                            fail("cover B")
                        if not certified(G, (need + 1) // 2, rng):
                            fail("Theorem B: %s %s" % (H, W))
                        cnt += 1
                    elif sum(sizes) <= NB - 1:
                        # tau <= sum over small modules + sum over large ones of tau(W_i v I)
                        cost = sum(tau_apex(W[i], N[i]) if sizes[i] > N[i] else e(W[i]) for i in range(h))
                        if not certified(G, (cost + 1) // 2, rng):
                            fail("Theorem B, large module: %s %s" % (H, W))
                        big += 1
    print("(B) %d substitutions with |W_i| <= |N_i| and at most %d vertices, %d with a larger module and at "
          "most %d vertices: no violation" % (cnt, NB, big, NB - 1))
    G = substitute((2, 1), (bip(4, 4), (0,)))
    if certified(G, 8, rng):
        fail("control B")
    print("control: one module K_{4,4} with one neighbour violates sum e(W_i) <= 2 nu: 16 > 2*4")


def part_C(rng):
    cnt = 0
    for h in range(2, 5):
        for H in graphs(h):
            tri = [t for t in combinations(range(h), 3) if all(H[a] >> b & 1 for a, b in combinations(t, 2))]
            packs = [T for r in range(len(tri) + 1) for T in combinations(tri, r)
                     if all(len(set(s) & set(t)) < 2 for s, t in combinations(T, 2))]
            for T in packs:
                left = list(H)
                for t in T:
                    for a, b in combinations(t, 2):
                        left[a] &= ~(1 << b)
                        left[b] &= ~(1 << a)
                if min(left) == 0:
                    continue
                for m, tries in ((2, None), (3, 40)):
                    pool = graphs(m)
                    choice = product(pool, repeat=h) if tries is None else \
                        [tuple(rng.choice(pool) for _ in range(h)) for _ in range(tries)] + [(clique(m),) * h]
                    for W in choice:
                        need = 2 * m * m * len(T) + sum(e(w) for w in W)
                        if not certified(substitute(H, W), (need + 1) // 2, rng):
                            fail("Theorem C: %s %s" % (H, W))
                        cnt += 1
    print("(C) %d uniform substitutions into graphs with at most 4 vertices: no violation" % cnt)
    if exact(clique(6), 6) is not None:
        fail("control C")
    print("control: K_3 with one triangle leaves no edge, and 2*4 + 3 = 11 > 2*nu(K_6) = 8")


def allowed(top, y, f):
    """top + 1 <= 2y - (4 - 2 sqrt 2) y^2 / f, decided in integers."""
    left = 4 * y * y - f * (2 * y - top - 1)          # condition: left <= 2 sqrt(2) y^2
    return left <= 0 or left * left <= 8 * y ** 4


def part_D(ND, rng):
    cnt = proper = 0
    for f in range(1, ND + 1):
        for F in graphs(f):
            top = max(bin(v).count('1') for v in F)
            for y in range(1, min(f, 6) + 1):
                if not allowed(top, y, f):
                    continue
                for h in graphs_cache(y):
                    if not certified(join(F, h), (e(F) + e(h) + 1) // 2, rng):
                        fail("Theorem D: %s %s" % (F, h))
                    cnt += 1
                    proper += top >= y
    print("(D) %d pairs (F, Y), |F| <= %d: no violation; %d of them with maximum degree >= |Y|" % (cnt, ND, proper))
    c = 0
    for f in range(2, 61):
        for y in range(2, f + 1):
            for k in range(y + 1, 2 * y):
                if not allowed(k - 1, y, f):
                    continue
                for twice_e in range(0, f * (k - 1) + 1, 2):
                    d = Fraction(twice_e, f)
                    pi = (k - d) * (k - d - 1) / (k * (k - 1))
                    if twice_e * Fraction(2 * y - k, k) < (1 - 2 * pi) * y * (y - 1):
                        fail("final inequality D: f=%d y=%d k=%d 2e=%d" % (f, y, k, twice_e))
                    c += 1
    print("(D) final inequality: %d cases, no violation" % c)
    if certified(join(clique(4), clique(1)), 3, rng):
        fail("control D")
    print("control: F = K_4, Y = K_1 does not satisfy the condition, and e(F) + e(Y) = 6 > 2*nu(K_5) = 4")


CACHE = {}


def graphs_cache(n):
    if n not in CACHE:
        CACHE[n] = graphs(n)
    return CACHE[n]


def main():
    rng = random.Random(3)
    part_A(int(sys.argv[1]), rng)
    part_B(int(sys.argv[2]), rng)
    part_C(rng)
    part_D(int(sys.argv[3]), rng)
    print("ALL CHECKS PASSED")


if __name__ == '__main__':
    main()
