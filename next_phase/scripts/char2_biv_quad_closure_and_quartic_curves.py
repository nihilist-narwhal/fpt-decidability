#!/usr/bin/env python3
"""Swarm Run 21: Char-2 Biv-Quad Closure (Thm 1A/1B) & Quartic Plane-Curve Audit (D=4)."""

def pc_deg_f2(nvars, axioms, max_d=5):
    """Exact dynamic F2-PC refutation degree via bitmask row-echelon (pure int)."""
    mon_by_deg = [[] for _ in range(max_d + 1)]
    for m in range(1 << nvars):
        d = m.bit_count()
        if d <= max_d: mon_by_deg[d].append(m)
    mon_list = [m for d in range(max_d + 1) for m in mon_by_deg[d]]
    mon_idx = {m: i for i, m in enumerate(mon_list)}
    ax_polys = []
    for ax in axioms:
        p = md = 0
        for m in ax: p ^= 1 << mon_idx[m]; md = max(md, m.bit_count())
        if p: ax_polys.append((p, md))
    for D in range(max_d + 1):
        basis, queue = {}, []
        def add(p):
            while p:
                b = p.bit_length() - 1
                if b in basis: p ^= basis[b]
                else: basis[b] = p; queue.append(p); return b == 0
            return False
        for p, md in ax_polys:
            if md <= D and add(p): return D
        lim = sum(len(mon_by_deg[k]) for k in range(D + 1))
        vmul = [[(1 << mon_idx[mon_list[i] | (1 << v)]) if (mon_list[i] | (1 << v)).bit_count() <= D else -1
                 for i in range(lim)] for v in range(nvars)]
        qi = 0
        while qi < len(queue):
            p = queue[qi]; qi += 1
            for v in range(nvars):
                q, ok, tmp = 0, True, p
                while tmp:
                    lsb = tmp & -tmp; nxt = vmul[v][lsb.bit_length() - 1]
                    if nxt < 0: ok = False; break
                    q ^= nxt; tmp ^= lsb
                if ok and q and add(q): return D
    return None

def smul(A, B, K):
    res = [set() for _ in range(K)]
    for i in range(K):
        for j in range(K - i):
            t = res[i + j]
            for ma in A[i]:
                for mb in B[j]:
                    m = ma | mb
                    if m in t: t.remove(m)
                    else: t.add(m)
    return res

def sadd(A, B, K): return [A[i] ^ B[i] for i in range(K)]
def sscale(A, c, K):
    res = [set() for _ in range(K)]
    for j in range(K):
        if (c >> j) & 1:
            for i in range(K - j): res[i + j] ^= A[i]
    return res
def svar(off, K): return [{1 << (off + i)} for i in range(K)]
def sconst(c, K): return [{0} if ((c >> i) & 1) else set() for i in range(K)]

def rmul(a, b, K):
    mask, r = (1 << K) - 1, 0
    while b:
        lsb = b & -b; r ^= (a << (lsb.bit_length() - 1)) & mask; b ^= lsb
    return r

def reval(cs, x, K):
    acc, xp = 0, 1
    for c in cs: acc ^= rmul(c, xp, K); xp = rmul(xp, x, K)
    return acc

def is_sat_as(r, uc, Rc, K):
    mask = (1 << K) - 1
    for x in range(1 << K):
        tr_u, rx = (reval(uc, x, K) << r) & mask, reval(Rc, x, K)
        for w in range(1 << K):
            if (rmul(w, w, K) ^ rmul(tr_u, w, K) ^ rx) == 0: return True
    return False

def build_as_axs(r, uc, Rc, K):
    X, W = svar(0, K), svar(K, K)
    Xp = [sconst(1, K)]
    for _ in range(4): Xp.append(smul(Xp[-1], X, K))
    U = [set() for _ in range(K)]
    for d, c in enumerate(uc): U = sadd(U, sscale(Xp[d], c, K), K)
    R = [set() for _ in range(K)]
    for d, c in enumerate(Rc): R = sadd(R, sscale(Xp[d], c, K), K)
    tU = sscale(U, (1 << r) if r < K else 0, K)
    return [a for a in sadd(sadd(smul(W, W, K), smul(tU, W, K), K), R, K) if a]

def audit_part1():
    print("=== PART 1A: 5-LINE CHAR-2 BIV-QUAD EQUIVALENCE & DEEP UNSAT PC DEGREE ===")
    seed = 20260421
    def nxt(mod):
        nonlocal seed; seed = (1103515245 * seed + 12345) & 0x7fffffff; return seed % mod
    tested = eq_ok = sat_cnt = unsat_cnt = deep_cnt = max_d = 0
    hist = {}
    for m, K in [(1, 2), (1, 3), (2, 1)]:
        N = 2 * m + K
        maskN, mask2m, maskm = (1 << N) - 1, (1 << (2 * m)) - 1, (1 << m) - 1
        for trial in range(60):
            lam = (1 | (nxt(1 << (N - 1)) << 1)) & maskN
            Lc = [1, (lam << 1) & maskN]  # L(x) = 1 + t*lam*x (non-constant unit)
            if trial % 2 == 0:
                # Deep adversarial: Q=0 at x=0, Q1=t^{2m+1} + t^{2m}*... so (0,0) solves mod t^{2m} AND UNSAT mod t^N!
                Qc = [0, nxt(1 << N) & ~1, nxt(1 << N) & ~1]
                Bc = [nxt(1 << K) << 1, nxt(1 << K) << 1]  # t | B so high-order Artin-Schreier!
                Q1c = [(1 << (N - 1)) ^ ((nxt(1 << K) << (2 * m)) & maskN), (nxt(1 << K) << (2 * m)) & maskN,
                       (nxt(1 << K) << (2 * m)) & maskN]
            else:
                Qc = [nxt(1 << N), nxt(1 << N), nxt(1 << N)]
                Bc = [nxt(1 << (K + m)), nxt(1 << (K + m))]
                Q1c = [nxt(1 << N), nxt(1 << N), nxt(1 << N)]
            s_orig = s_eq = s_low = False
            for x in range(1 << N):
                Lx, Qx, Bx, Q1x = reval(Lc, x, N), reval(Qc, x, N), reval(Bc, x, N), reval(Q1c, x, N)
                Rx = (rmul(rmul(Lx, Lx, N), Q1x, N) ^ rmul(Qx, Qx, N)
                      ^ ((rmul(rmul(Bx, Lx, N), Qx, N) << m) & maskN)) & mask2m
                for y in range(1 << N):
                    es = (rmul(Lx, y, N) ^ Qx) & maskm
                    e1 = (rmul(y, y, N) ^ ((rmul(Bx, y, N) << m) & maskN) ^ Q1x) & maskN
                    if es == 0 and (e1 & mask2m) == 0: s_low = True
                    if es == 0 and e1 == 0: s_orig = True
                    if Rx == 0 and e1 == 0: s_eq = True
            tested += 1; assert s_orig == s_eq; eq_ok += 1
            if s_orig: sat_cnt += 1
            else:
                unsat_cnt += 1
                if s_low: deep_cnt += 1
                if N <= 4:
                    X, Y = svar(0, N), svar(N, N); X2, Y2 = smul(X, X, N), smul(Y, Y, N)
                    LS = sadd(sconst(Lc[0], N), sscale(X, Lc[1], N), N)
                    QS = sadd(sadd(sconst(Qc[0], N), sscale(X, Qc[1], N), N), sscale(X2, Qc[2], N), N)
                    BS = sadd(sconst(Bc[0], N), sscale(X, Bc[1], N), N)
                    Q1S = sadd(sadd(sconst(Q1c[0], N), sscale(X, Q1c[1], N), N), sscale(X2, Q1c[2], N), N)
                    Est = sadd(smul(LS, Y, N), QS, N)[:m]
                    E1S = sadd(sadd(Y2, sscale(smul(BS, Y, N), 1 << m, N), N), Q1S, N)
                    d = pc_deg_f2(2 * N, [a for a in Est + E1S if a], max_d=4)
                    assert d is not None and d <= 4
                    max_d = max(max_d, d); hist[d] = hist.get(d, 0) + 1
    print(f"5-line equiv: {eq_ok}/{tested} exact, SAT={sat_cnt}, UNSAT={unsat_cnt} (deep mod t^2m={deep_cnt}), N<=4 max d_PC={max_d}, hist={hist}")

    print("\n=== PART 1B: STANDALONE DEG-4 ARTIN-SCHREIER (eps0=1, eps1=1, K=3..5) ===")
    cases = [
        ("eps0=1, K=3, r=1", 3, 1, [1, 2, 0], [2, 0, 1, 0, 1]),         # (x^2+x)^2 + t (UNSAT at t^1 after shift!)
        ("eps0=1, K=4, r=2", 4, 2, [1, 2, 2], [8, 0, 1, 0, 1]),         # (x^2+x)^2 + t^3 (deep UNSAT mod t^4!)
        ("eps1=1, K=4, r=2", 4, 2, [1, 2, 1], [8, 4, 2 + 4, 0, 2]),     # t(x^2+x)^2 + t^2(x^2+x) + t^3
        ("eps0+eps1, K=4, r=2", 4, 2, [1, 2, 1], [8, 4, 1+2+4, 0, 1+2]),
        ("eps1=1, K=5, r=3", 5, 3, [1, 2, 1], [8, 4, 2 + 4, 0, 2]),     # UNSAT mod t^5 (already mod t^4)
    ]
    for idx in range(80):
        r = 1 + (idx % 3)
        uc = [1 | (nxt(8) << 1), nxt(8) << 1, nxt(8) << 1]
        Rc = [nxt(4) << 2, nxt(4) << 2, 2 ^ (nxt(4) << 2), nxt(4) << 2, 2 ^ (nxt(4) << 2)]
        if not is_sat_as(r, uc, Rc, 4):
            cases.append((f"rand_eps1_{idx}", 4, r, uc, Rc))
            if len(cases) >= 30: break
    hist_as, max_as, k5_u = {}, 0, 0
    for name, K, r, uc, Rc in cases:
        if is_sat_as(r, uc, Rc, K): continue
        if K <= 4:
            d = pc_deg_f2(2 * K, build_as_axs(r, uc, Rc, K), max_d=5)
            assert d is not None and d <= 5
            max_as = max(max_as, d); hist_as[d] = hist_as.get(d, 0) + 1
        else:
            k5_u += 1
    print(f"Artin-Schreier UNSAT: K<=4 count={sum(hist_as.values())}, max d_PC={max_as}, hist={hist_as}; K=5 UNSAT={k5_u}")

def audit_part2_quartics():
    print("\n=== PART 2: F2 QUARTIC BASES (32,768) & D=4 OBSTRUCTIONS ===")
    mons = [(a, b) for d in range(5) for a in range(d + 1) for b in [d - a]]
    m2b = {m: i for i, m in enumerate(mons)}
    pts = [(0, 0), (1, 0), (0, 1), (1, 1)]
    ev = [[(x**a) * (y**b) & 1 for x, y in pts] for a, b in mons]
    dx = [[(a & 1) * (x**max(0, a - 1)) * (y**b) & 1 for x, y in pts] for a, b in mons]
    dy = [[(b & 1) * (x**a) * (y**max(0, b - 1)) & 1 for x, y in pts] for a, b in mons]
    qmons = [(a, b) for d in range(3) for a in range(d + 1) for b in [d - a]]
    sq_set = {sum((1 << m2b[(2*a, 2*b)]) for j, (a, b) in enumerate(qmons) if (gm >> j) & 1) for gm in range(64)}
    cmons = [(a, b) for d in range(4) for a in range(d + 1) for b in [d - a]]
    ldiv = set()
    for L in [[(1,0)], [(1,0),(0,0)], [(0,1)], [(0,1),(0,0)], [(1,0),(0,1)], [(1,0),(0,1),(0,0)]]:
        cur = [0]
        for a, b in cmons:
            c = 0
            for la, lb in L: c ^= 1 << m2b[(a + la, b + lb)]
            cur.extend([v ^ c for v in cur])
        ldiv.update(cur)
    by_r, cats = {k: 0 for k in range(5)}, {}
    for fm in range(1 << 15):
        ok, rc = True, 0
        for pi in range(4):
            v = g1 = g2 = 0; tmp = fm
            while tmp:
                lsb = tmp & -tmp; i = lsb.bit_length() - 1; tmp ^= lsb
                v ^= ev[i][pi]; g1 ^= dx[i][pi]; g2 ^= dy[i][pi]
            if v == 0:
                if g1 or g2: ok = False; break
                rc += 1
        if ok:
            by_r[rc] += 1; k = (rc, fm in sq_set, fm in ldiv); cats[k] = cats.get(k, 0) + 1
    print(f"All-singular F2 quartics: {sum(by_r.values())}/32768, by |V0|={by_r}")
    for (rc, sq, ld), cnt in sorted(cats.items()):
        print(f"  |V0|={rc} sq={int(sq)} ldiv={int(ld)}: {cnt:4d}")
    N = 4; X, Y = svar(0, N), svar(N, N)
    A, B = sadd(smul(X, X, N), X, N), sadd(smul(Y, Y, N), Y, N)
    G = sadd(sadd(smul(X, X, N), smul(X, Y, N), N), sadd(smul(Y, Y, N), sconst(1, N), N), N)
    F_norm = sadd(sadd(smul(A, A, N), smul(A, B, N), N), sadd(smul(B, B, N), sconst(8, N), N), N)
    F_c2 = sadd(sadd(smul(G, G, N), sscale(G, 4, N), N), sconst(8, N), N)
    F_ir3 = sadd(sadd(sadd(smul(A, A, N), smul(B, B, N), N),
                      smul(smul(X, Y, N), sadd(sadd(X, Y, N), sconst(1, N), N), N), N),
                 sadd(sscale(sadd(smul(X, X, N), smul(Y, Y, N), N), 2, N), sconst(8, N), N), N)
    for lbl, F in [("F2 |V0|=4 norm (A^2+AB+B^2)+t^3 mod t^4", F_norm),
                   ("F2 |V0|=3 conic^2 G^2+t^2*G+t^3 mod t^4", F_c2),
                   ("F2 |V0|=3 irred A^2+B^2+xy(x+y+1)+t(x^2+y^2)+t^3 mod t^4", F_ir3)]:
        print(f"  {lbl}: exact d_PC = {pc_deg_f2(2 * N, [a for a in F if a], max_d=5)}")
    def mul3(a, b): return [(sum(a[i]*b[j-i] for i in range(j+1))) % 3 for j in range(4)]
    def to3(n): return [(n // (3**k)) % 3 for k in range(4)]
    sat3 = any((lambda g2: g2[0]==0 and g2[1]==0 and g2[2]==0 and (g2[3]+1)%3==0)(
               mul3(*([( [(mul3(to3(xi),to3(xi))[k]+mul3(to3(yi),to3(yi))[k]-(1 if k==0 else 0))%3 for k in range(4)] )]*2)))
               for xi in range(81) for yi in range(81))
    print(f"  F3 |V0|=4 conic^2 (x^2+y^2-1)^2+t^3 mod t^4: {'SAT' if sat3 else 'UNSAT (deep N=4, 4 smooth-free roots)'}")

if __name__ == "__main__":
    audit_part1(); audit_part2_quartics()
