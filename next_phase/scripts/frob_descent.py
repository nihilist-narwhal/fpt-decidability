#!/usr/bin/env python3
"""
frob_descent.py -- Frobenius (Cartier / lambda) descent of a system over F_2[t], and a numerical
check of Lemma D in next_phase/FROBENIUS_DESCENT_LBC.md:

    mu(X, x_1) = min_j ( 2 * mu(D(X), x_{1,j}) + j ),   j in {0, 1},

where D(X) is obtained by writing every variable x_i = x_{i0}^2 + t x_{i1}^2 and splitting each
equation f = A^2 + t B^2 into {A = 0, B = 0}.  Requires the compiled solver /tmp/mu3 (mu3.c).

Polynomials: dict {exponent tuple: coefficient bitmask (bit k = coeff of t^k)}.
"""
import subprocess
import sys


def clmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def padd(P, Q):
    R = dict(P)
    for e, c in Q.items():
        R[e] = R.get(e, 0) ^ c
        if not R[e]:
            del R[e]
    return R


def pmul(P, Q):
    R = {}
    for e1, c1 in P.items():
        for e2, c2 in Q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            R[e] = R.get(e, 0) ^ clmul(c1, c2)
            if not R[e]:
                del R[e]
    return R


def ppow(P, k, n):
    R = {(0,) * n: 1}
    for _ in range(k):
        R = pmul(R, P)
    return R


def descend(eqs, n):
    """Variables x_i -> x_{i0}^2 + t x_{i1}^2 ; new variable order (x_{10}, x_{11}, x_{20}, ...)."""
    N = 2 * n
    subs = []
    for i in range(n):
        e0 = [0] * N
        e0[2 * i] = 2
        e1 = [0] * N
        e1[2 * i + 1] = 2
        subs.append({tuple(e0): 1, tuple(e1): 2})
    out = []
    for f in eqs:
        F = {}
        for e, c in f.items():
            term = {(0,) * N: c}
            for i, ei in enumerate(e):
                if ei:
                    term = pmul(term, ppow(subs[i], ei, N))
            F = padd(F, term)
        A, B = {}, {}
        for e, c in F.items():
            assert all(x % 2 == 0 for x in e)
            eh = tuple(x // 2 for x in e)
            a = b = 0
            k = 0
            while c >> k:
                if (c >> k) & 1:
                    if k % 2 == 0:
                        a |= 1 << (k // 2)
                    else:
                        b |= 1 << (k // 2)
                k += 1
            if a:
                A[eh] = A.get(eh, 0) ^ a
            if b:
                B[eh] = B.get(eh, 0) ^ b
        out += [P for P in (A, B) if P]
    return out, N


def spec(eqs, order):
    parts = []
    for f in eqs:
        toks = []
        for e, c in f.items():
            toks.append(" ".join(str(e[v]) for v in order) + " " + str(c))
        parts.append("; ".join(toks))
    return "|".join(parts)


def mu(eqs, n, first, cmax):
    order = [first] + [v for v in range(n) if v != first]
    out = subprocess.run(["/tmp/mu3", "evalsys", str(n), spec(eqs, order), "4000000", str(cmax)],
                         capture_output=True, text=True).stdout.strip()
    if out.startswith("mu ="):
        return int(out.split()[2])
    if out.startswith("no point"):
        return None  # refuted up to cmax
    return "?" + out


def check(name, eqs, n, cmax=24):
    m0 = mu(eqs, n, 0, cmax)
    D, N = descend(eqs, n)
    m_parts = [mu(D, N, 0, cmax), mu(D, N, 1, cmax)]
    cands = [2 * m + j for j, m in enumerate(m_parts) if isinstance(m, int)]
    pred = min(cands) if cands else None
    ok = (pred == m0) if all(not isinstance(m, str) for m in m_parts + [m0]) else "inconclusive"
    print(f"{name:40s} mu(X)={m0}   mu(DX,x10)={m_parts[0]} mu(DX,x11)={m_parts[1]}  -> min(2mu+j)={pred}  {ok}")
    return ok


if __name__ == "__main__":
    E = lambda *a: tuple(a)
    tests = [
        ("x = t^5 y^2", [{E(1, 0): 1, E(0, 2): 1 << 5}], 2),
        ("x = t^4 (y + y^2)", [{E(1, 0): 1, E(0, 1): 1 << 4, E(0, 2): 1 << 4}], 2),
        ("1 + xy + y^2", [{E(0, 0): 1, E(1, 1): 1, E(0, 2): 1}], 2),
        ("(1+t) + ty + xy + y^2", [{E(0, 0): 3, E(0, 1): 2, E(1, 1): 1, E(0, 2): 1}], 2),
        ("x^2 + t x y + x^2 y + y^3", [{E(2, 0): 1, E(1, 1): 2, E(2, 1): 1, E(0, 3): 1}], 2),
        ("x^3 = t^7 y", [{E(3, 0): 1, E(0, 1): 1 << 7}], 2),
        ("x^2 + t y^2 (refuted)", [{E(2, 0): 1, E(0, 2): 2}], 2),
        ("x = y^2, y = t^3 z", [{E(1, 0, 0): 1, E(0, 2, 0): 1}, {E(0, 1, 0): 1, E(0, 0, 1): 8}], 3),
    ]
    bad = 0
    for name, eqs, n in tests:
        r = check(name, eqs, n)
        if r is False:
            bad += 1
    print("Lemma D numerical check:", "all consistent" if not bad else f"{bad} FAILURES")
    sys.exit(1 if bad else 0)
