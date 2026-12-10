import random
from itertools import combinations
def pc_f2(n, polys, d, target=1):
    mons, idx, deg_end = [], {}, []
    for k in range(d + 1):
        for c in combinations(range(n), k):
            m = sum(1 << v for v in c); idx[m] = len(mons); mons.append(m)
        deg_end.append(len(mons))
    m_lt, piv, q = deg_end[d - 1], {}, []
    def add_v(v):
        while v:
            b = v.bit_length() - 1; p = piv.get(b)
            if p is None:
                piv[b] = v
                if b < m_lt: q.append(v)
                return
            v ^= p
    enc = lambda poly: sum((1 << idx[m]) for m in poly if m.bit_count() <= d)
    for p in polys: add_v(enc(p))
    tvec, mul, qi = enc([0]) if target == 1 else enc(target), [[idx[m | (1 << i)] for i in range(n)] for m in mons[:m_lt]], 0
    while qi < len(q):
        if target == 1 and 0 in piv: return True
        g, qi = q[qi], qi + 1; bits, tmp = [], g
        while tmp: lsb = tmp & -tmp; bits.append(lsb.bit_length() - 1); tmp ^= lsb
        for i in range(n):
            v = 0
            for b in bits: v ^= 1 << mul[b][i]
            add_v(v)
    while tvec:
        p = piv.get(tvec.bit_length() - 1)
        if p is None: return False
        tvec ^= p
    return True
def eval_q2(q, x, r):
    c, a, s, m = q
    return c ^ (((a ^ s) & x).bit_count() & 1) ^ (sum(((m[i] & (x >> (i + 1) << (i + 1))).bit_count() & 1) for i in range(r) if (x >> i) & 1) & 1)
def grad_q2(q, x, r):
    g = q[1]
    for i in range(r):
        if (x >> i) & 1: g ^= q[3][i]
    return g
def q2_slices(qs, r, N):
    out = [set() for _ in range(N)]; ad = lambda l, m: out[l].symmetric_difference_update((m,)) if l < N else None
    for k, (c, a, s, m) in enumerate(qs):
        if c: ad(k, 0)
        for i in range(r):
            if (a >> i) & 1: [ad(k + l, 1 << (l * r + i)) for l in range(N - k)]
            if (s >> i) & 1: [ad(k + 2 * l, 1 << (l * r + i)) for l in range(N)]
            for j in range(i + 1, r):
                if (m[i] >> j) & 1: [ad(k + l1 + l2, (1 << (l1 * r + i)) | (1 << (l2 * r + j))) for l1 in range(N - k) for l2 in range(N - k - l1)]
    return [sorted(p) for p in out]
def symp_rk(m, r):
    rows, rk = list(m), 0
    for col in range(r):
        p = next((i for i in range(rk, r) if (rows[i] >> col) & 1), -1)
        if p >= 0:
            rows[rk], rows[p] = rows[p], rows[rk]; rk += 1
            for i in range(r):
                if i != rk - 1 and ((rows[i] >> col) & 1): rows[i] ^= rows[rk - 1]
    return rk // 2
def rmat(rng, r):
    m = [0] * r
    for i in range(r):
        for j in range(i + 1, r):
            if rng.randrange(2): m[i] |= 1 << j; m[j] |= 1 << i
    return m
def solve_q2(r, pts, vals, rng):
    pairs, piv = [(i, j) for i in range(r) for j in range(i + 1, r)], {}; nv = 1 + r + len(pairs)
    for p, val in zip(pts, vals):
        row = 1 | (p << 1) | sum((1 << (1 + r + k)) for k, (i, j) in enumerate(pairs) if ((p >> i) & 1) and ((p >> j) & 1))
        for b in sorted(piv, reverse=True):
            if (row >> b) & 1: row ^= piv[b][0]; val ^= piv[b][1]
        if row == 0:
            if val: return None
        else: piv[row.bit_length() - 1] = (row, val)
    sol = [rng.randrange(2) for _ in range(nv)]
    for b in sorted(piv): pr, pv = piv[b]; sol[b] = pv ^ (sum(sol[j] for j in range(nv) if j != b and ((pr >> j) & 1)) & 1)
    m = [0] * r
    for k, (i, j) in enumerate(pairs):
        if sol[1 + r + k]: m[i] |= 1 << j; m[j] |= 1 << i
    return (sol[0], sum(sol[1 + i] << i for i in range(r)), 0, m)
def make_split_n2(r, tm, rng):
    for _ in range(30000):
        m1, m2 = rmat(rng, r), rmat(rng, r); m3 = [m1[i] ^ m2[i] for i in range(r)]
        if min(symp_rk(m1, r), symp_rk(m2, r), symp_rk(m3, r)) < tm: continue
        c1, c2, l1, l2 = rng.randrange(2), rng.randrange(2), rng.randrange(1 << r), rng.randrange(1 << r)
        v0 = [x for x in range(1 << r) if eval_q2((c1, l1, 0, m1), x, r) == 0 and eval_q2((c2, l2, 0, m2), x, r) == 0]
        if not (2 <= len(v0) <= 8): continue
        for p1, p2 in combinations(v0[:4], 2):
            a1, a2 = grad_q2((0, 0, 0, m1), p1, r), grad_q2((0, 0, 0, m2), p2, r)
            f10, f20, f30 = (c1, a1, l1 ^ a1, m1), (c2, a2, l2 ^ a2, m2), (c1 ^ c2, a1 ^ a2, (l1 ^ a1) ^ (l2 ^ a2), m3)
            s1, s2, s3, s0, ok = [], [], [], [], True
            for x in v0:
                g1, g2 = grad_q2(f10, x, r), grad_q2(f20, x, r)
                if g1 == 0 and g2 == 0: s0.append(x)
                elif g1 == 0: s1.append(x)
                elif g2 == 0: s2.append(x)
                elif g1 == g2: s3.append(x)
                else: ok = False; break
            if not ok or not (s1 and s2) or not all(any(eval_q2(q, x, r) == 0 and grad_q2(q, x, r) for x in range(1 << r)) for q in (f10, f20, f30)): continue
            pts = s1 + s2 + s3 + s0
            f11, f21 = solve_q2(r, pts, [1] * len(s1) + [0] * len(s2) + [1] * len(s3 + s0), rng), solve_q2(r, pts, [0] * len(s1) + [1] * len(s2) + [0] * len(s3 + s0), rng)
            if f11 and f21: return f10, f20, f11, f21, (len(s1), len(s2), len(s3), len(s0))
    return None
def audit_part1(rng):
    print("=== PART 1: SPLIT-L1/L2 MULTI-SUBSPACE N=2 PAIRS (F2[t]/(t^2)) ===")
    for r, tm, cnt in [(3, 1, 15), (4, 1, 15), (5, 2, 12), (6, 2, 5)]:
        hist, max_pd = {}, 0
        for idx_i in range(cnt):
            inst = make_split_n2(r, tm, rng)
            if not inst: continue
            f10, f20, f11, f21, sz = inst; assert sz[2] == 0
            polys = q2_slices([f10, f11], r, 2) + q2_slices([f20, f21], r, 2)
            d = next(dd for dd in (2, 3, 4, 5, 6) if pc_f2(2 * r, polys, dd)); hist[d] = hist.get(d, 0) + 1
            if idx_i == 0:
                base = q2_slices([f10], r, 1) + q2_slices([f20], r, 1)
                for j in range(r):
                    g1 = ([0] if (f10[1] >> j) & 1 else []) + [1 << u for u in range(r) if (f10[3][j] >> u) & 1]
                    for k in range(r):
                        g2 = ([0] if (f20[1] >> k) & 1 else []) + [1 << u for u in range(r) if (f20[3][k] >> u) & 1]
                        prod = set(); [prod.symmetric_difference_update((a | b,)) for a in g1 for b in g2]
                        if prod: max_pd = max(max_pd, next(dd for dd in (2, 3, 4, 5) if pc_f2(r, base, dd, sorted(prod))))
        print(f"  r={r} m>={tm} 2way: tested={sum(hist.values()):2d}/{cnt:2d}  d_PC={hist}  max_deg(g1_j*g2_k)={max_pd}")
def audit_n4_allm2(rng):
    print("\n=== PART 2A: DEEP N=4 UNSAT LIFTS OF r=4 all_m2 (F2[t]/(t^4), n=16) ===")
    m1_r23, m2_r23 = [2, 1, 8, 4], [10, 5, 2, 1]
    w_r23 = next(x for x in range(16) if grad_q2((0, 0, 0, m2_r23), x, 4) == grad_q2((1, 0, 0, m1_r23), 11, 4))
    print(f"  Run23 witness: G0_quad(w)={eval_q2((0, 0, 9, m2_r23), w_r23, 4)} (==1 => Prop.3C blocks ALL N=4 lifts!)")
    wits = []
    for _ in range(20000):
        m1, m2 = rmat(rng, 4), rmat(rng, 4); m3 = [m1[i] ^ m2[i] for i in range(4)]
        if min(symp_rk(m1, 4), symp_rk(m2, 4), symp_rk(m3, 4)) < 2: continue
        c1, c2, l1, l2 = rng.randrange(2), rng.randrange(2), rng.randrange(16), rng.randrange(16)
        v0 = [x for x in range(16) if eval_q2((c1, l1, 0, m1), x, 4) == 0 and eval_q2((c2, l2, 0, m2), x, 4) == 0]
        if len(v0) != 1: continue
        p0, a1, a2 = v0[0], rng.randrange(16), grad_q2((0, 0, 0, m2), v0[0], 4)
        h0, g0, f30 = (c1, a1, l1 ^ a1, m1), (c2, a2, l2 ^ a2, m2), (c1 ^ c2, a1 ^ a2, (l1 ^ a1) ^ (l2 ^ a2), m3)
        gh = grad_q2(h0, p0, 4)
        if gh == 0: continue
        w = next(x for x in range(16) if grad_q2((0, 0, 0, m2), x, 4) == gh)
        if eval_q2((0, 0, g0[2], m2), w, 4) == 0 and all(any(eval_q2(q, x, 4) == 0 and grad_q2(q, x, 4) for x in range(16)) for q in (h0, g0, f30)):
            wits.append((h0, g0, p0, gh, w))
            if len(wits) >= 6: break
    hist = {}
    for h0, g0, p0, gh, w in wits:
        m2, c1_h = g0[3], rng.randrange(2); h1_pts = [x for x in range(16) if ((gh & x).bit_count() & 1) == c1_h]
        good = [(x, grad_q2((0, 0, 0, m2), x, 4), eval_q2((0, grad_q2((0, 0, 0, m2), x, 4) ^ g0[2], 0, m2), x, 4)) for x in h1_pts
                if sum(eval_q2((0, grad_q2((0, 0, 0, m2), x, 4) ^ g0[2], 0, m2), y, 4) == eval_q2((0, grad_q2((0, 0, 0, m2), x, 4) ^ g0[2], 0, m2), x, 4) for y in h1_pts) == 2]
        _, ag1, cg2 = rng.choice(good); m_h1, m_g1, a_h1 = rmat(rng, 4), rmat(rng, 4), rng.randrange(16)
        h1, a_g1 = (c1_h ^ eval_q2((0, a_h1, 0, m_h1), p0, 4), a_h1, 0, m_h1), ag1 ^ grad_q2((0, 0, 0, m_g1), p0, 4)
        g1, h2, g2_0, h3 = (eval_q2((0, a_g1, 0, m_g1), p0, 4), a_g1, 0, m_g1), (rng.randrange(2), rng.randrange(16), 0, rmat(rng, 4)), (0, rng.randrange(16), 0, rmat(rng, 4)), (rng.randrange(2), rng.randrange(16), 0, rmat(rng, 4))
        g2, d_vec, lift = (cg2 ^ eval_q2(g2_0, p0, 4), g2_0[1], 0, g2_0[3]), 1 << ((w & -w).bit_length() - 1), None
        for fd in (0, d_vec):
            for cg3 in (0, 1):
                ph, pg = q2_slices([h0, h1, h2, h3], 4, 4), q2_slices([g0, g1, (g2[0], g2[1] ^ fd, g2[2] ^ fd, g2[3]), (cg3, 0, 0, [0] * 4)], 4, 4)
                ev = lambda poly, st: sum(((st & m) == m) for m in poly) & 1
                sat3 = any(ev(ph[2], p0 | (x1 << 4) | (x2 << 8)) == 0 and ev(pg[2], p0 | (x1 << 4)) == 0 for x1 in h1_pts for x2 in range(16))
                sat4 = any(all(ev(p, p0 | (x1 << 4) | (x2 << 8) | (x3 << 12)) == 0 for p in ph + pg) for x1 in h1_pts for x2 in range(16) for x3 in range(16))
                if sat3 and not sat4: lift = ph + pg; break
            if lift: break
        assert lift is not None; d = 3 if pc_f2(16, lift, 3) else (4 if pc_f2(16, lift, 4) else 5); hist[d] = hist.get(d, 0) + 1
    print(f"  deep N=4 all_m2 (G0_quad(w)=0): verified {len(wits)}/6 SAT mod t^3 & UNSAT mod t^4 -> d_PC={hist}")
def pc_f3(n, polys, d):
    mons, idx, deg_end = [], {}, []
    def gen(pos, rem, cur):
        if pos == n:
            if rem == 0: idx[cur] = len(mons); mons.append(cur)
        else:
            for e in range(min(2, rem) + 1): gen(pos + 1, rem - e, cur + (e,))
    for k in range(d + 1): gen(0, k, ()); deg_end.append(len(mons))
    m_lt, piv, q = deg_end[d - 1], {}, []
    def add_v(vec):
        while vec:
            b = max(vec); p = piv.get(b)
            if p is None:
                inv = vec[b]; nv = {k: (v * inv) % 3 for k, v in vec.items()}; piv[b] = nv
                if b < m_lt: q.append(nv)
                return
            c = vec[b]
            for k, pv in p.items():
                nv = (vec.get(k, 0) - c * pv) % 3
                if nv: vec[k] = nv
                elif k in vec: del vec[k]
    for p in polys: add_v({idx[m]: v % 3 for m, v in p.items() if v % 3})
    mul, qi = [[idx[m[:i] + (1 if m[i] == 2 else m[i] + 1,) + m[i + 1:]] for i in range(n)] for m in mons[:m_lt]], 0
    while qi < len(q):
        if 0 in piv: return True
        g, qi = q[qi], qi + 1
        for i in range(n):
            nv = {}
            for b, val in g.items():
                nb = mul[b][i]; nv[nb] = (nv.get(nb, 0) + val) % 3
                if nv[nb] == 0: del nv[nb]
            add_v(nv)
    return 0 in piv
def audit_f3(rng):
    print("\n=== PART 2B: F3, r=3, N=2 LIFTS OF all_qrank>=2 (n=6 F3-vars) ===")
    pts = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]
    ev3 = lambda q, x: (q[0] + sum(q[1][i] * x[i] for i in range(3)) + sum(q[2][i][j] * x[i] * x[j] for i in range(3) for j in range(i, 3))) % 3
    gr3 = lambda q, x: tuple((q[1][i] + 2 * q[2][i][i] * x[i] + sum(q[2][min(i, j)][max(i, j)] * x[j] for j in range(3) if j != i)) % 3 for i in range(3))
    def rk3(m):
        mat, rk = [[(2 * m[i][i] if i == j else m[min(i, j)][max(i, j)]) % 3 for j in range(3)] for i in range(3)], 0
        for col in range(3):
            p = next((i for i in range(rk, 3) if mat[i][col]), -1)
            if p >= 0:
                mat[rk], mat[p] = mat[p], mat[rk]; inv = mat[rk][col]; mat[rk] = [(v * inv) % 3 for v in mat[rk]]; rk += 1
                for i in range(3):
                    if i != rk - 1 and mat[i][col]: f = mat[i][col]; mat[i] = [(mat[i][j] - f * mat[rk - 1][j]) % 3 for j in range(3)]
        return rk
    def sl3(q0, q1):
        p0, p1 = {}, {}
        def ad(d, m, c):
            c %= 3
            if c: d[m] = (d.get(m, 0) + c) % 3
            if d.get(m, 1) == 0: del d[m]
        ad(p0, (0,) * 6, q0[0]); ad(p1, (0,) * 6, q1[0])
        for i in range(3):
            e0, e1 = tuple(1 if k == i else 0 for k in range(6)), tuple(1 if k == 3 + i else 0 for k in range(6))
            ad(p0, e0, q0[1][i]); ad(p1, e1, q0[1][i]); ad(p1, e0, q1[1][i])
            for j in range(i, 3):
                m00 = tuple((1 if k == i else 0) + (1 if k == j else 0) for k in range(6)); ad(p0, m00, q0[2][i][j]); ad(p1, m00, q1[2][i][j])
                if i == j: ad(p1, tuple(1 if k in (i, 3 + i) else 0 for k in range(6)), 2 * q0[2][i][i])
                else: ad(p1, tuple(1 if k in (i, 3 + j) else 0 for k in range(6)), q0[2][i][j]); ad(p1, tuple(1 if k in (j, 3 + i) else 0 for k in range(6)), q0[2][i][j])
        return [p0, p1]
    hist, tested, rq = {}, 0, lambda: (rng.randrange(3), [rng.randrange(3) for _ in range(3)], [[rng.randrange(3) if j >= i else 0 for j in range(3)] for i in range(3)])
    for _ in range(40000):
        q10, q20 = rq(), rq(); v0 = [x for x in pts if ev3(q10, x) == 0 and ev3(q20, x) == 0]
        if not v0 or not all(any(all((l1 * gr3(q10, x)[j] + l2 * gr3(q20, x)[j]) % 3 == 0 for j in range(3)) for l1, l2 in ((1, 0), (0, 1), (1, 1), (1, 2))) for x in v0): continue
        if not all(rk3([[(l1 * q10[2][i][j] + l2 * q20[2][i][j]) % 3 for j in range(3)] for i in range(3)]) >= 2 and any(ev3(((l1 * q10[0] + l2 * q20[0]) % 3, [(l1 * q10[1][i] + l2 * q20[1][i]) % 3 for i in range(3)], [[(l1 * q10[2][i][j] + l2 * q20[2][i][j]) % 3 for j in range(3)] for i in range(3)]), x) == 0 and any(gr3(((l1 * q10[0] + l2 * q20[0]) % 3, [(l1 * q10[1][i] + l2 * q20[1][i]) % 3 for i in range(3)], [[(l1 * q10[2][i][j] + l2 * q20[2][i][j]) % 3 for j in range(3)] for i in range(3)]), x)) for x in pts) for l1, l2 in ((1, 0), (0, 1), (1, 1), (1, 2))): continue
        for _ in range(200):
            q11, q21 = rq(), rq()
            if all(any(all((l1 * gr3(q10, x)[j] + l2 * gr3(q20, x)[j]) % 3 == 0 for j in range(3)) and (l1 * ev3(q11, x) + l2 * ev3(q21, x)) % 3 != 0 for l1, l2 in ((1, 0), (0, 1), (1, 1), (1, 2))) for x in v0):
                d = next(dd for dd in (2, 3, 4, 5, 6) if pc_f3(6, sl3(q10, q11) + sl3(q20, q21), dd))
                hist[(len(v0), d)] = hist.get((len(v0), d), 0) + 1; tested += 1; break
        if tested >= 15: break
    print(f"  F3 r=3 N=2 all_qrank>=2 tested={tested}, (|V0|, d_PC)={hist}")
if __name__ == "__main__":
    rng = random.Random(20260405); audit_part1(rng); audit_n4_allm2(rng); audit_f3(rng)
