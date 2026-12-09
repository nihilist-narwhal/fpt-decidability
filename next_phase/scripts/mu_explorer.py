#!/usr/bin/env python3
"""
mu_explorer.py -- exact computation of the minimal order
    mu(X, s) = min{ ord_t s(x) : x in X(F_2[[t]]), s(x) != 0 }
for a hypersurface X = {f = 0} in A^n over F_2[[t]] (see next_phase/STRATEGY_PIVOT_MO.md).

Method (rigorous in both directions, p = 2):
  * Elements of F_2[[t]] truncated mod t^M are Python ints (bit i = coeff of t^i);
    multiplication is carry-less.
  * Lower bound: for c = 0, 1, 2, ... explore the tree of approximate solutions
    x mod t^k with f(x) = 0 mod t^k, pruning nodes once s(x) = 0 mod t^{c+1}
    (that is, ord s > c). If the tree dies out, no R-point has ord s <= c (a proof).
  * Upper bound: a node x~ (a polynomial in t) is CERTIFIED if for some i
        ord f(x~) > 2 ord d_i f(x~)   and   ord f(x~) - ord d_i f(x~) > c,
    because then Hensel's lemma (in x_i alone) gives an R-point x with
    ord(x - x~) > c, so s(x) = s(x~) mod t^{c+1} and ord s(x) = ord s(x~) <= c.
  * Any node reaching depth Dmax, or exceeding the node budget, makes the
    result INCONCLUSIVE (reported as a lower bound only).
"""
import random
import sys

BIG = 512  # truncation for "exact" evaluation of polynomials in t


def cl_mul(a, b, M):
    """Carry-less product of a and b, truncated mod t^M."""
    mask = (1 << M) - 1
    a &= mask
    b &= mask
    r = 0
    while b and a:
        if b & 1:
            r ^= a
        a = (a << 1) & mask
        b >>= 1
    return r


def ordt(a):
    """Order in t of a; a large sentinel if a == 0."""
    if a == 0:
        return 10**9
    return (a & -a).bit_length() - 1


class Poly:
    """Polynomial in x_1..x_n with coefficients in F_2[t]: dict exps -> bitmask."""

    def __init__(self, n, terms):
        self.n = n
        self.terms = {e: c for e, c in terms.items() if c}

    def eval(self, xs, M):
        maxe = [0] * self.n
        for e in self.terms:
            for i, ei in enumerate(e):
                maxe[i] = max(maxe[i], ei)
        pw = []
        for i in range(self.n):
            row = [1]
            for _ in range(maxe[i]):
                row.append(cl_mul(row[-1], xs[i], M))
            pw.append(row)
        tot = 0
        mask = (1 << M) - 1
        for e, c in self.terms.items():
            m = c & mask
            for i, ei in enumerate(e):
                if ei:
                    m = cl_mul(m, pw[i][ei], M)
                    if not m:
                        break
            tot ^= m
        return tot

    def deriv(self, i):
        """Partial derivative d/dx_i in characteristic 2."""
        nt = {}
        for e, c in self.terms.items():
            if e[i] % 2 == 1:
                e2 = list(e)
                e2[i] -= 1
                e2 = tuple(e2)
                nt[e2] = nt.get(e2, 0) ^ c
        return Poly(self.n, nt)

    def height(self):
        return max((c.bit_length() - 1 for c in self.terms.values()), default=0)

    def __str__(self):
        def tp(c):
            bits = [i for i in range(c.bit_length()) if c >> i & 1]
            s = "+".join(("1" if b == 0 else ("t" if b == 1 else f"t^{b}")) for b in bits)
            return f"({s})" if len(bits) > 1 else s

        def mon(e):
            v = "xyzwuv"
            return "*".join(f"{v[i]}^{ei}" if ei > 1 else v[i] for i, ei in enumerate(e) if ei) or "1"

        return " + ".join(f"{tp(c)}*{mon(e)}" for e, c in sorted(self.terms.items()))


def search(f, s, derivs, c, Dmax, budget):
    """Returns ('cert', ord_s, point) | ('dead',) | ('inconcl', reason)."""
    n = f.n
    stack = [(0, (0,) * n)]
    nodes = 0
    inconcl = False
    while stack:
        k, xs = stack.pop()
        nodes += 1
        if nodes > budget:
            return ("inconcl", "budget")
        if k >= c + 1:
            sv = s.eval(xs, c + 1)
            if sv == 0:
                continue  # ord s > c on this whole branch
            # try to certify the polynomial point xs
            fv = f.eval(xs, BIG)
            os_ = ordt(s.eval(xs, BIG))
            if fv == 0 and os_ <= c:
                return ("cert", os_, xs)
            of = ordt(fv)
            for d in derivs:
                od = ordt(d.eval(xs, BIG))
                if of > 2 * od and of - od > c and os_ <= c:
                    return ("cert", os_, xs)
        if k >= Dmax:
            inconcl = True
            continue
        for b in range(1 << n):
            nx = tuple(xs[i] | (((b >> i) & 1) << k) for i in range(n))
            if f.eval(nx, k + 1) == 0:
                stack.append((k + 1, nx))
    return ("inconcl", "depth") if inconcl else ("dead",)


def mu(f, s, cmax=24, Dmax=40, budget=200000):
    derivs = [f.deriv(i) for i in range(f.n)]
    derivs = [d for d in derivs if d.terms]
    for c in range(cmax + 1):
        r = search(f, s, derivs, c, Dmax, budget)
        if r[0] == "cert":
            return ("exact", c)
        if r[0] == "inconcl":
            return ("lower", c, r[1])  # proved: mu >= c
    return ("lower", cmax + 1, "cmax")


# ---------------------------------------------------------------- sanity tests
def T(k):
    return 1 << k


def sanity():
    # f = x - t^h y^2 , s = x : mu = h
    for h in range(0, 7):
        f = Poly(2, {(1, 0): 1, (0, 2): T(h)})
        s = Poly(2, {(1, 0): 1})
        r = mu(f, s)
        assert r == ("exact", h), (h, r)
    # f = x^2 + t y^2  (anisotropic): only x=y=0, so mu = infinity (lower bounds only)
    f = Poly(2, {(2, 0): 1, (0, 2): T(1)})
    s = Poly(2, {(1, 0): 1})
    r = mu(f, s, cmax=10)
    assert r[0] == "lower", r
    # f = x^2 + t y^2 + t^3 z^2 : x^2 + t y^2 = t^3 z^2 ; s = x: orders forced
    print("sanity OK")


def random_poly(n, d, h, rng, nterms):
    mons = [e for e in _monomials(n, d)]
    terms = {}
    for e in rng.sample(mons, min(nterms, len(mons))):
        terms[e] = rng.randrange(1, 1 << (h + 1))
    return Poly(n, terms)


def _monomials(n, d):
    if n == 0:
        yield ()
        return
    for a in range(d + 1):
        for rest in _monomials(n - 1, d - a):
            yield (a,) + rest


def hill_climb(n, d, h, iters, seed, nterms=6):
    """Search for f (degree <= d, height <= h) maximizing the exact finite mu(f, x)."""
    rng = random.Random(seed)
    s = Poly(n, {tuple(1 if i == 0 else 0 for i in range(n)): 1})
    best, bestf = -1, None
    cur = random_poly(n, d, h, rng, nterms)
    curv = -1
    mons = list(_monomials(n, d))
    for it in range(iters):
        cand = Poly(n, dict(cur.terms))
        # mutate: change / add / delete a coefficient
        e = rng.choice(mons)
        cand.terms[e] = rng.randrange(0, 1 << (h + 1))
        cand = Poly(n, cand.terms)
        if not cand.terms:
            continue
        r = mu(cand, s, cmax=6 * (h + 1) + 6, Dmax=8 * (h + 2) + 16, budget=60000)
        v = r[1] if r[0] == "exact" else -1
        if v >= curv or rng.random() < 0.05:
            cur, curv = cand, v
        if v > best:
            best, bestf = v, cand
    return best, bestf


if __name__ == "__main__":
    sanity()
    if len(sys.argv) > 1 and sys.argv[1] == "climb":
        n, d, iters = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        for h in range(0, int(sys.argv[5]) + 1):
            best, bf = hill_climb(n, d, h, iters, seed=1000 + h)
            print(f"n={n} d={d} h={h}: max exact mu found = {best}   f = {bf}", flush=True)
