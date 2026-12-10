#!/usr/bin/env python3
"""Exact zero-float verification for Swarm Run 31 (Theorems 1A, 1B, 2, 3)."""
import math

M = 60

def ps_add(a, b, p): return [(x + y) % p for x, y in zip(a, b)]
def ps_sub(a, b, p): return [(x - y) % p for x, y in zip(a, b)]
def ps_zero(): return [0] * M
def ps_const(c, p): r = [0] * M; r[0] = c % p; return r
def ps_t(k, c=1, p=2): r = [0] * M; (r.__setitem__(k, c % p) if 0 <= k < M else None); return r
def ps_val(a): return next((i for i, x in enumerate(a) if x), M)

def ps_mul(a, b, p):
    r = [0] * M
    for i, x in enumerate(a):
        if x:
            for j in range(M - i):
                if b[j]: r[i + j] = (r[i + j] + x * b[j]) % p
    return r

def ps_pow(a, e, p):
    r, b = ps_const(1, p), a
    while e:
        if e & 1: r = ps_mul(r, b, p)
        b = ps_mul(b, b, p); e >>= 1
    return r

def ps_inv_unit(a, p):
    assert a[0] % p != 0
    inv0 = pow(a[0], p - 2, p)
    r = [inv0] + [0] * (M - 1)
    for i in range(1, M):
        r[i] = (-sum(a[k] * r[i - k] for k in range(1, i + 1)) * inv0) % p
    return r

def ps_div(a, b, p):
    va, vb = ps_val(a), ps_val(b)
    assert vb < M and va >= vb
    return ps_mul(a[vb:] + [0] * vb, ps_inv_unit(b[vb:] + [0] * vb, p), p)

def eval_poly(terms, ys, p):
    acc = ps_zero()
    for coef, exps in terms:
        t = coef
        for y, e in zip(ys, exps):
            if e: t = ps_mul(t, ps_pow(y, e, p), p)
        acc = ps_add(acc, t, p)
    return acc

def hasse_deriv(terms, j, k, p):
    out = []
    for coef, exps in terms:
        if exps[j] >= k:
            c = math.comb(exps[j], k) % p
            if c:
                ne = list(exps); ne[j] -= k
                out.append(([(x * c) % p for x in coef], tuple(ne)))
    return out

def hensel_1var(terms, y0, j, p):
    y, dt = list(y0), hasse_deriv(terms, j, 1, p)
    for _ in range(12):
        g = eval_poly(terms, y, p)
        if ps_val(g) >= M - 4: break
        y[j] = ps_sub(y[j], ps_div(g, eval_poly(dt, y, p), p), p)
    return y

def suite1_thm1a():
    for p in (2, 3):
        ys = [ps_add(ps_t(1, 1, p), ps_t(4, 1, p), p), ps_add(ps_t(2, 1, p), ps_t(5, 1, p), p),
              ps_add(ps_t(3, 1, p), ps_t(6, 1, p), p)]
        base = [(ps_t(2, 1, p), (4, 0, 0)), (ps_const(1, p), (1, 2, 0)),
                (ps_const(1, p), (0, 1, 1)), (ps_t(3, 1, p), (0, 0, 3))]
        F = base + [(ps_sub(ps_zero(), eval_poly(base, ys, p), p), (0, 0, 0))]
        a0 = [ps_t(1, 1, p), ps_t(2, 1, p), ps_t(3, 1, p)]
        mu, g0 = 5, eval_poly(F, a0, p)
        D = eval_poly(hasse_deriv(F, 0, 1, p), a0, p)
        assert ps_val(g0) > mu and ps_val(D) + 1 == mu
        for k in range(2, 5):
            dk = eval_poly(hasse_deriv(F, 0, k, p), a0, p)
            assert ps_val(dk) + k >= mu
            assert ps_val(dk) + (k - 1) * ps_val(g0) - k * ps_val(D) >= k - 1
        assert ps_val(eval_poly(F, hensel_1var(F, a0, 0, p), p)) >= M - 4
    print("Suite 1 (Theorem 1A: Hasse-derivative Hensel lift, p=2,3): PASS")

def suite2_thm1b():
    for p, s, e in ((2, 3, 2), (3, 3, 1), (2, 4, 2)):
        pe = p ** e
        for vals in ((0, 0, 0, 0), (5, 2, 7, 1), (11, 11, 11, 11), (3, 9, 4, 8)):
            G = ps_zero()
            for i in range(s):
                G = ps_add(G, ps_mul(ps_t(i, 1, p), ps_pow(ps_t(vals[i], 1, p), pe, p), p), p)
            exp = min(i + pe * vals[i] for i in range(s))
            if exp < M: assert ps_val(G) == exp
    # Rescaled s=2, N=3 complete intersection: P1(u0,u2)=u0*u1+t^2*u2^2+t^2*u0^3+c1, P2=u0*u2+u1^2+u1^3+c2
    for p in (2, 3):
        us = [ps_add(ps_const(1, p), ps_t(3, 1, p), p), ps_add(ps_const(1, p), ps_t(4, 1, p), p),
              ps_add(ps_const(1, p), ps_t(5, 1, p), p)]
        b1 = [(ps_const(1, p), (1, 1, 0)), (ps_t(2, 1, p), (0, 0, 2)), (ps_t(2, 1, p), (3, 0, 0))]
        b2 = [(ps_const(1, p), (1, 0, 1)), (ps_const(1, p), (0, 2, 0)), (ps_const(1, p), (0, 3, 0))]
        P1 = b1 + [(ps_sub(ps_zero(), eval_poly(b1, us, p), p), (0, 0, 0))]
        P2 = b2 + [(ps_sub(ps_zero(), eval_poly(b2, us, p), p), (0, 0, 0))]
        u = [ps_const(1, p), ps_const(1, p), ps_const(1, p)]
        dP1 = [hasse_deriv(P1, j, 1, p) for j in (0, 2)]
        dP2 = [hasse_deriv(P2, j, 1, p) for j in (0, 2)]
        for _ in range(10):
            f1, f2 = eval_poly(P1, u, p), eval_poly(P2, u, p)
            if ps_val(f1) >= M and ps_val(f2) >= M: break
            j00, j01 = eval_poly(dP1[0], u, p), eval_poly(dP1[1], u, p)
            j10, j11 = eval_poly(dP2[0], u, p), eval_poly(dP2[1], u, p)
            det = ps_sub(ps_mul(j00, j11, p), ps_mul(j01, j10, p), p)
            assert ps_val(det) == 0  # unimodular over O_{K_1}!
            invd = ps_inv_unit(det, p)
            u[0] = ps_sub(u[0], ps_mul(ps_sub(ps_mul(j11, f1, p), ps_mul(j01, f2, p), p), invd, p), p)
            u[2] = ps_sub(u[2], ps_mul(ps_sub(ps_mul(j00, f2, p), ps_mul(j10, f1, p), p), invd, p), p)
        assert ps_val(eval_poly(P1, u, p)) >= M and ps_val(eval_poly(P2, u, p)) >= M
    print("Suite 2 (Theorem 1B: Joint (A2) encoding & Multivariate Hensel): PASS")

def suite3_thm2():
    p, pe = 2, 16
    e3_5 = [tuple(1 if i in t else 0 for i in range(5)) for t in ((0,1,2),(0,1,3),(0,1,4),(0,2,3),(0,2,4),(0,3,4),(1,2,3),(1,2,4),(1,3,4),(2,3,4))]
    for deg, r, mons in (
        (2, 3, [(1, 1, 0), (0, 1, 1), (1, 0, 1)]),
        (3, 5, e3_5),
    ):
        for j in range(r): assert sum(1 for m in mons if m[j]) % 2 == 0  # grad Q_init(1)=0!
        ks = [1, 3, 5, 7, 9][:r]
        xs = [ps_add(ps_t(1, 1, p), ps_t(2, 1, p), p) for _ in range(r)]
        terms = [(ps_const(1, p), (0,) * r + (2,)), (ps_t(6, 1, p), (0,) * r + (1,))]
        terms += [(ps_t(1, 1, p), m + (0,)) for m in mons]
        for j, k in enumerate(ks):
            ex = [0] * (r + 1); ex[j] = pe; terms.append((ps_t(k, 1, p), tuple(ex)))
        F = terms + [(ps_sub(ps_zero(), eval_poly(terms, xs + [ps_t(4, 1, p)], p), p), (0,) * (r + 1))]
        y = [ps_t(1, 1, p) if i < deg - 1 else ps_zero() for i in range(r)] + [ps_zero()]
        j = deg - 1; C = eval_poly(F, y, p); D = eval_poly(hasse_deriv(F, j, 1, p), y, p)
        assert ps_val(D) == deg
        y[j] = ps_div(C, D, p)
        assert ps_val(eval_poly(F, hensel_1var(F, y, j, p), p)) >= M - 4
    print("Suite 3 (Theorem 2: All-degree multilinear closure past singular grad=0): PASS")

def suite4_thm3():
    # (a) Exhaustive F_2 classification of homogeneous quadratics with NO smooth zero (m=1..4)
    for m in range(1, 5):
        pairs = [(i, j) for i in range(m) for j in range(i, m)]
        for mask in range(1 << len(pairs)):
            has_sm = False
            for u in range(1 << m):
                val = 0
                for b, (i, j) in enumerate(pairs):
                    if (mask >> b) & 1: val ^= ((u >> i) & 1) & ((u >> j) & 1)
                if val: continue
                if any(sum(((u >> (j if i == k else i)) & 1) for b, (i, j) in enumerate(pairs)
                           if i != j and ((mask >> b) & 1) and (i == k or j == k)) % 2 for k in range(m)):
                    has_sm = True; break
            if not has_sm:
                rows = [0] * m
                for b, (i, j) in enumerate(pairs):
                    if i != j and ((mask >> b) & 1): rows[i] ^= 1 << j; rows[j] ^= 1 << i
                rk = 0
                for col in range(m):
                    piv = next((r for r in range(rk, m) if (rows[r] >> col) & 1), None)
                    if piv is not None:
                        rows[rk], rows[piv] = rows[piv], rows[rk]
                        for r in range(m):
                            if r != rk and ((rows[r] >> col) & 1): rows[r] ^= rows[rk]
                        rk += 1
                assert rk in (0, 2)
                if rk == 2:
                    for u in range(1 << m):
                        in_rad = all(sum(((u >> (j if i == k else i)) & 1) for b, (i, j) in enumerate(pairs)
                                         if i != j and ((mask >> b) & 1) and (i == k or j == k)) % 2 == 0 for k in range(m))
                        val = sum(((u >> i) & 1) & ((u >> j) & 1) for b, (i, j) in enumerate(pairs) if (mask >> b) & 1) % 2
                        assert (val == 0) == in_rad
    # (b) Odd-char p=3 diagonal quadratic lift & (c) Char-2 binary norm shift-Hensel lift
    p = 3
    ws = [ps_add(ps_t(1, 1, p), ps_t(3, 2, p), p), ps_add(ps_t(1, 2, p), ps_t(4, 1, p), p), ps_t(2, 1, p)]
    Gb = [(ps_const(1, p), (2, 0, 0)), (ps_const(2, p), (0, 2, 0)), (ps_t(1, 1, p), (0, 0, 2))]
    G = Gb + [(ps_sub(ps_zero(), eval_poly(Gb, ws, p), p), (0, 0, 0))]
    assert ps_val(eval_poly(G, hensel_1var(G, [ps_t(1, 1, p), ps_t(1, 2, p), ps_t(2, 1, p)], 0, p), p)) >= M - 4
    B, gam = 4, ps_add(ps_const(1, 2), ps_t(3, 1, 2), 2)
    Nb = [(ps_t(1, 1, 2), (2, 0)), (ps_t(B + 1, 1, 2), (1, 1)), (gam, (0, 2))]
    NF = Nb + [(ps_sub(ps_zero(), eval_poly(Nb, [ps_add(ps_const(1, 2), ps_t(2, 1, 2), 2),
                                                 ps_add(ps_const(1, 2), ps_t(1, 1, 2), 2)], 2), 2), (0, 0))]
    u0, v0 = ps_zero(), ps_zero()
    for _ in range(15):
        vr = ps_val(eval_poly(NF, [u0, v0], 2))
        if vr >= 2 * (B + 1): break
        if vr % 2 == 0: v0 = ps_add(v0, ps_t(vr // 2, 1, 2), 2)
        else: u0 = ps_add(u0, ps_t((vr - 1) // 2, 1, 2), 2)
    assert ps_val(eval_poly(NF, hensel_1var(NF, [u0, v0], 0, 2), 2)) >= M - 4
    print("Suite 4 (Theorem 3: F_2 quadratic classification + odd-p & char-2 lifts): PASS")

if __name__ == "__main__":
    suite1_thm1a(); suite2_thm1b(); suite3_thm2(); suite4_thm3()
    print("ALL 4/4 SUITES PASSED (exact zero-float arithmetic).")
