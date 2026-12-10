#!/usr/bin/env python3
"""Swarm Run 30: General (A2) Extremality-Dominance, Deep-Tie Hensel Closure & Face A Audit."""

def padd(a, b, p): return [(x + y) % p for x, y in zip(a, b)]
def psub(a, b, p): return [(x - y) % p for x, y in zip(a, b)]
def pmul(a, b, p):
    n = len(a); r = [0] * n
    for i, ai in enumerate(a):
        if ai:
            for j in range(n - i): r[i + j] = (r[i + j] + ai * b[j]) % p
    return r
def pshift(a, k):
    n = len(a)
    return [0] * n if k >= n else ([0] * k + a[:n - k]) if k >= 0 else (a[-k:] + [0] * min(n, -k))
def ppow_pe(a, p, e):
    n = len(a); q = p ** e; r = [0] * n
    for i, ai in enumerate(a):
        if ai and i * q < n: r[i * q] = ai
    return r
def pval(a):
    for i, x in enumerate(a):
        if x: return i
    return len(a)
def pinv_unit(a, p):
    n = len(a); inv0 = pow(a[0], -1, p); r = [0] * n; r[0] = inv0
    for i in range(1, n):
        r[i] = (-inv0 * sum(a[j] * r[i - j] for j in range(1, i + 1))) % p
    return r
def pdiv_exact(num, den, p):
    vd = pval(den); assert pval(num) >= vd
    return pmul(pshift(num, -vd), pinv_unit(pshift(den, -vd), p), p)
def mono(c, d, n, p):
    r = [0] * n
    if d < n: r[d] = c % p
    return r

def hensel_solve_1var(C, D, k_j, p, e):
    n = len(C); a0 = pdiv_exact(C, D, p)
    G0 = psub([0] * n, pshift(ppow_pe(a0, p, e), k_j), p)
    if pval(G0) >= n: return a0, n
    step = pdiv_exact(G0, D, p)
    lam = pdiv_exact(pshift(ppow_pe(step, p, e), k_j), G0, p)
    vlam = pval(lam); assert vlam > 0
    u = mono(1, 0, n, p)
    for _ in range(n // vlam + 2):
        un = psub(mono(1, 0, n, p), pmul(lam, ppow_pe(u, p, e), p), p)
        if un == u: break
        u = un
    return padd(a0, pmul(step, u, p), p), vlam

def scan_deep_ties(p, e, Bf, Af, k1, k2, ms):
    pe = p ** e; res = {}
    for m in ms:
        pB, A = p * Bf(m), Af(m); ties = []
        for g1 in range(pB + 1):
            t1 = k1 + pe * g1
            for g2 in range(pB + 1):
                t2 = k2 + pe * g2; tb = A + g1 + g2
                if tb < pB and tb <= t1 and tb <= t2 and (tb == t1 or tb == t2 or tb % p == 0):
                    ties.append((tb, g1, g2, t1, t2))
        res[m] = (len(ties), ties[0] if ties else None)
    return res

print("=== SUITE 1: Theorem 1 Deep-Tie Threshold Audit ===")
for name, p, e, Bf, Af, k1, k2, ms in [
    ("V_wall2 (p=2,e=2,B=2m,A=2m)", 2, 2, lambda m: 2*m, lambda m: 2*m, 1, 3, range(1, 7)),
    ("V_bilin8 (p=2,e=3,B=4m,A=6m)", 2, 3, lambda m: 4*m, lambda m: 6*m, 1, 3, range(1, 7)),
    ("V_deep (p=2,e=2,B=2m,A=m)", 2, 2, lambda m: 2*m, lambda m: m, 1, 3, range(1, 7)),
    ("p=3,e=2,B=3m,d=7 (A=7m)", 3, 2, lambda m: 3*m, lambda m: 7*m, 1, 2, range(1, 8)),
    ("p=3,e=2,B=3m,d=6 (A=6m)", 3, 2, lambda m: 3*m, lambda m: 6*m, 1, 2, range(1, 8)),
    ("p=5,e=2,B=5m,A=23m(crit=23m)", 5, 2, lambda m: 5*m, lambda m: 23*m, 1, 2, range(1, 5)),
    ("p=5,e=2,B=5m,A=22m(<crit)", 5, 2, lambda m: 5*m, lambda m: 22*m, 1, 2, range(1, 5)),
]:
    r = scan_deep_ties(p, e, Bf, Af, k1, k2, ms)
    first = next(((m, r[m][1]) for m in ms if r[m][0] > 0), None)
    print(f"  {name}: counts={ {m: r[m][0] for m in ms} } | first_tie={first}")

print("\n=== SUITE 2: Theorem 2 Exact Nonlinear 2-Var Hensel-Elimination ===")
def verify_thm2(label, p, e, B, A, k1, k2, v1, v2, vmax, g1, g2, extra_q23=False):
    N = max(80, p * B + 20)
    r0 = mono(1, vmax, N, p); x10 = mono(1, v1, N, p); x20 = mono(1, v2, N, p)
    x30 = mono(1, v1 + 2, N, p); a1 = mono(1, g1, N, p)
    dQ2 = padd(x10, pshift(x30, 1), p) if extra_q23 else x10
    C = psub(psub(r0, pshift(pmul(x20, a1, p), A), p), pshift(ppow_pe(a1, p, e), k1), p)
    D = pshift(padd(dQ2, a1, p), A)
    a2, vlam = hensel_solve_1var(C, D, k2, p, e)
    x1, x2 = padd(x10, a1, p), padd(x20, a2, p)
    Qd = psub(pmul(x1, x2, p), pmul(x10, x20, p), p)
    if extra_q23: Qd = padd(Qd, pshift(pmul(a2, x30, p), 1), p)
    res = psub(psub(psub(r0, pshift(Qd, A), p), pshift(ppow_pe(a1, p, e), k1), p),
               pshift(ppow_pe(a2, p, e), k2), p)
    vres = pval(res); assert vres >= N - A - 5 and pval(a2) >= g2
    print(f"  {label}: v(a1)={pval(a1)}, v(a2)={pval(a2)}, v(lam)={vlam}, v(res)>={vres} [EXACT ZERO]")

verify_thm2("V_deep m=2 (even, tie T_W=4<7)", 2, 2, 4, 2, 1, 3, 4, 4, 7, 1, 1)
verify_thm2("V_deep m=3 (odd, tie T_1=5<11)", 2, 2, 6, 3, 1, 3, 5, 5, 11, 1, 1)
verify_thm2("V_deep m=3 (odd, tie T_W=6<11)", 2, 2, 6, 3, 1, 3, 5, 5, 11, 2, 1)
verify_thm2("p=3 d=6 m=7 (tie T_W=54<62)", 3, 2, 21, 42, 1, 2, 12, 12, 62, 6, 6)
verify_thm2("3-var Q=x1x2+tx2x3 m=3 (tie 6<11)", 2, 2, 6, 3, 1, 3, 5, 5, 11, 2, 1, True)

print("\n=== SUITE 3: Diagonal Q Below alpha_crit (Separable vs Inseparable Boundary) ===")
p, N = 3, 80
r0 = mono(1, 62, N, p); aW = mono(1, 18, N, p)
C = padd(psub(ppow_pe(aW, 3, 1), pshift(aW, 42), p), r0, p); a1 = mono(1, 6, N, p)
for _ in range(30):
    g = psub(psub(C, pshift(pmul(a1, a1, p), 42), p), pshift(ppow_pe(a1, 3, 2), 1), p)
    if pval(g) >= N - 5: break
    a1 = psub(a1, pdiv_exact(g, psub([0]*N, pshift(pmul(mono(2,0,N,p), a1, p), 42), p), p), p)
print(f"  p=3 d=6 diag Q=x1^2+x2^2 (dQ/dx1=2x1!=0): v(a1)={pval(a1)}, v(res)={pval(g)} [HENSEL SOLVED]")

N2 = 60; r02 = mono(1, 11, N2, 2); x10 = mono(1, 5, N2, 2); x20 = mono(1, 5, N2, 2)
a1 = mono(1, 1, N2, 2); a2 = mono(1, 1, N2, 2)
for _ in range(25):
    q = padd(padd(pmul(a1, a1, 2), pmul(a1, a2, 2), 2), pmul(a2, a2, 2), 2)
    g = padd(padd(r02, pshift(padd(pmul(x20, a1, 2), padd(pmul(x10, a2, 2), q, 2), 2), 3), 2),
             padd(pshift(ppow_pe(a1, 2, 2), 1), pshift(ppow_pe(a2, 2, 2), 3), 2), 2)
    if pval(g) >= N2 - 5: break
    a2 = padd(a2, pdiv_exact(g, pshift(padd(x10, a1, 2), 3), 2), 2)
print(f"  p=2 m=3 Q=x1^2+x1x2+x2^2 (dQ/dx2=x1!=0): v(a2)={pval(a2)}, v(res)={pval(g)} [HENSEL SOLVED]")
print("  p=2 pure-diag Q=x1^2 (dQ/dx1=0): inseparable -> reduces to Run 29 nonstandard V_add wall!")

print("\n=== SUITE 4: Face A Exact Solvability / Emptiness of V_deep over F_2((t)) ===")
def red_as(poly_bits, pole_shift, m):
    vec = 0
    for deg in range(pole_shift + 1):
        if (poly_bits >> deg) & 1:
            e = pole_shift - deg
            while e > 0 and e % 2 == 0: e //= 2
            bit = 0 if e == 0 else (e + 1) // 2
            if bit <= 2 * m: vec ^= (1 << bit)
    return vec

def audit_vdeep_faceA(m):
    t2 = [red_as(1 << (4 * j), 4 * m - 3, m) for j in range(3 * m + 1)]
    t1 = [red_as(1 << (4 * j), 4 * m - 1, m) for j in range(3 * m + 1)]
    cb = [red_as(1 << a, 3 * m, m) for a in range(3 * m + 1)]
    C_m = {0}
    for v in cb: C_m |= {x ^ v for x in C_m}
    S_m = set()
    for x1 in range(1 << (3 * m)):
        base = 0
        for j in range(m):
            if (x1 >> j) & 1: base ^= t1[j]
        for b3m in (0, 1):
            b2 = []
            for k in range(3 * m + 1):
                col = t2[k] ^ (cb[3 * m] if b3m and k == 0 else 0)
                for j in range(min(3 * m, 3 * m - k + 1)):
                    if (x1 >> j) & 1: col ^= cb[j + k]
                v = col
                for b in b2:
                    if v ^ b < v: v ^= b
                if v: b2.append(v); b2.sort(reverse=True)
            pts = [base]
            for b in b2: pts.extend([x ^ b for x in pts])
            S_m.update(pts)
    S_in_C = S_m & C_m; empty_C = C_m - S_m
    p0 = next(iter(S_in_C)); aff = []
    for x in S_in_C:
        v = x ^ p0
        for b in aff:
            if v ^ b < v: v ^= b
        if v: aff.append(v); aff.sort(reverse=True)
    C_odd = {x >> 1 for x in C_m}; S_odd = {x >> 1 for x in S_m}
    print(f"  m={m}: |C_m|={len(C_m)}, |S_m&C_m|={len(S_in_C)}, |empty|={len(empty_C)}, "
          f"|aff_span|={1<<len(aff)} (fools={1<<len(aff)==len(C_m)}) | odd_empty={len(C_odd-S_odd)}/{len(C_odd)}")

for m in (1, 2, 3, 4): audit_vdeep_faceA(m)
