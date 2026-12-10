"""Swarm Run 23: All-dimension quadratic pairs (s=2, D=2) PC ceiling & pencil audit.
Pure int, zero floats. Run with: python3 -u -W error alldim_quad_pairs_pc_audit.py"""
import random
from itertools import combinations

def qmon(r): return [()] + [(i,) for i in range(r)] + [(i, i) for i in range(r)] + [(i, j) for i in range(r) for j in range(i + 1, r)]
def or_all(ds):
    a = 0
    for d in ds: a |= d
    return a
def gf2_mdata(r):
    ms, out = qmon(r), []
    for m in ms:
        v, ds = 0, [0] * r
        for x in range(1 << r):
            b = [(x >> i) & 1 for i in range(r)]
            if not m: val = 1
            elif len(m) == 1: val = b[m[0]]; ds[m[0]] |= (1 << x)
            elif m[0] == m[1]: val = b[m[0]]
            else:
                i, j = m; val = b[i] & b[j]
                if b[j]: ds[i] |= (1 << x)
                if b[i]: ds[j] |= (1 << x)
            if val: v |= (1 << x)
        out.append((v, tuple(ds)))
    return ms, out
def pmask(r, terms):
    idx = {m: k for k, m in enumerate(qmon(r))}; mk = 0
    for t in terms: mk ^= (1 << idx[tuple(sorted(t))])
    return mk
def canon_f1_gf2(r):
    reps = []
    for m in range(r // 2 + 1):
        q, w0 = r - 2 * m, 2 * m
        bopts = [[]] if m == 0 else [[(2*i, 2*i+1) for i in range(m)], [(2*i, 2*i+1) for i in range(m)] + [(0, 0), (1, 1)]]
        ropts = [[]] + ([[(w0, w0)], [(w0,)], [(w0, w0), (w0,)]] if q >= 1 else []) + ([[(w0, w0), (w0 + 1,)]] if q >= 2 else [])
        reps += [pmask(r, b + rd + ([()] if c else [])) for b in bopts for rd in ropts for c in (0, 1)]
    return sorted(set(reps))
def srank_gf2(mask, r):
    rows, k = [0] * r, 1 + 2 * r
    for i in range(r):
        for j in range(i + 1, r):
            if (mask >> k) & 1: rows[i] |= (1 << j); rows[j] |= (1 << i)
            k += 1
    rk = 0
    for col in range(r):
        piv = next((i for i in range(rk, r) if (rows[i] >> col) & 1), -1)
        if piv < 0: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(r):
            if i != rk and ((rows[i] >> col) & 1): rows[i] ^= rows[rk]
        rk += 1
    return rk // 2
def fmt(mask, ms): return " + ".join("1" if not m else "*".join(f"x{i}" for i in m) for k, m in enumerate(ms) if (mask >> k) & 1) or "0"
def exhaustive_gf2(r):
    ms, md = gf2_mdata(r); M, full = len(ms), (1 << (1 << r)) - 1
    pij = [(i, j) for i in range(r) for j in range(i + 1, r)]; sreps = []
    for f1 in canon_f1_gf2(r):
        v1, d1 = 0, [0] * r
        for k in range(M):
            if (f1 >> k) & 1:
                v1 ^= md[k][0]
                for i in range(r): d1[i] ^= md[k][1][i]
        if (~v1) & full & or_all(d1): sreps.append((f1, v1, d1, srank_gf2(f1, r)))
    u_q, u_m2, tf_all, tf_q, tf_m2 = [], 0, [], [], []
    for f1, v1, d1, m1 in sreps:
        z1, v2, d2, f2, gp = (~v1) & full, 0, [0] * r, 0, 0
        for step in range(1, 1 << M):
            g = step ^ (step >> 1); bit = (g ^ gp).bit_length() - 1; gp = g
            f2 ^= (1 << bit); mv, mds = md[bit]; v2 ^= mv
            for i in range(r): d2[i] ^= mds[i]
            if f2 == f1 or not (((~v2) & full) & or_all(d2)): continue
            if not ((~(v1 ^ v2)) & full & or_all([d1[i] ^ d2[i] for i in range(r)])): continue
            cm = z1 & ((~v2) & full)
            if cm == 0:
                if m1 >= 1:
                    m2, m3 = srank_gf2(f2, r), srank_gf2(f1 ^ f2, r)
                    if m2 >= 1 and m3 >= 1:
                        if len(u_q) < 400: u_q.append((f1, f2))
                        if m1 >= 2 and m2 >= 2 and m3 >= 2: u_m2 += 1
                continue
            rk2 = 0
            for i, j in pij: rk2 |= (d1[i] & d2[j]) ^ (d1[j] & d2[i])
            if (cm & rk2) == 0:
                vc = cm.bit_count(); tf_all.append((f1, f2, vc))
                if m1 >= 1:
                    m2, m3 = srank_gf2(f2, r), srank_gf2(f1 ^ f2, r)
                    if m2 >= 1 and m3 >= 1:
                        tf_q.append((f1, f2, vc))
                        if m1 >= 2 and m2 >= 2 and m3 >= 2: tf_m2.append((f1, f2, vc))
    return len(sreps), u_q, u_m2, tf_all, tf_q, tf_m2

def pc_ref_gf2(n, raw_ax, deg):
    if deg <= 1:
        B = {}
        for ax in raw_ax:
            if any(len(m) > deg for m in ax): continue
            bm = 0
            for m in ax: bm ^= (1 << (0 if not m else m[0] + 1))
            while bm:
                p = bm.bit_length() - 1
                if p in B: bm ^= B[p]
                else: B[p] = bm; break
        return 0 in B
    ml = [0] + [sum(1 << i for i in c) for d in range(1, deg + 1) for c in combinations(range(n), d)]
    mi = {mk: i for i, mk in enumerate(ml)}
    mt = [[mi.get(mk | (1 << v), -1) for mk in ml] for v in range(n)]
    llim = sum(1 for mk in ml if mk.bit_count() < deg); B, Q = {}, []
    def ins(v):
        while v:
            p = v.bit_length() - 1
            if p in B: v ^= B[p]
            else:
                B[p] = v
                if p == 0: return True
                if p < llim: Q.append(v)
                return False
        return False
    for ax in raw_ax:
        if any(len(m) > deg for m in ax): continue
        v = 0
        for m in ax:
            mk = 0
            for i in m: mk |= (1 << i)
            v ^= (1 << mi[mk])
        if ins(v): return True
    qi = 0
    while qi < len(Q):
        v = Q[qi]; qi += 1
        for var in range(n):
            row, nv, tmp = mt[var], 0, v
            while tmp: lsb = tmp & -tmp; nv ^= (1 << row[lsb.bit_length() - 1]); tmp ^= lsb
            if ins(nv): return True
    return False

def dpc(n, ax, mx=4): return next((d for d in range(mx + 1) if pc_ref_gf2(n, ax, d)), -1)

def raw_ax(r, N, layers):
    ms, out = qmon(r), []
    for s in range(N):
        ts = set()
        for k in range(s + 1):
            mk, rem = layers[k], s - k
            while mk:
                lsb = mk & -mk; m = ms[lsb.bit_length() - 1]; mk ^= lsb
                if not m:
                    if rem == 0: ts ^= {()}
                elif len(m) == 1: ts ^= {(m[0]*N + rem,)}
                else:
                    for a in range(rem + 1): ts ^= {tuple(sorted((m[0]*N + a, m[1]*N + rem - a)))}
        out.append(ts)
    return out

def sat_gf2(r, N, L1, L2):
    e1, e2, vals = [list(s) for s in raw_ax(r, N, L1)], [list(s) for s in raw_ax(r, N, L2)], [0]*(r*N)
    def ev(ts):
        a = 0
        for t in ts: a ^= 1 if not t else (vals[t[0]] if len(t) == 1 else (vals[t[0]] & vals[t[1]]))
        return a
    def dfs(lay):
        if lay == N: return True
        for b in range(1 << r):
            for i in range(r): vals[i*N + lay] = (b >> i) & 1
            if ev(e1[lay]) == 0 and ev(e2[lay]) == 0 and dfs(lay + 1): return True
        return False
    return dfs(0)

def audit_lifts(rng, r, N, pool, target=30):
    M, dh, deep, tested = len(qmon(r)), {}, 0, 0
    for p1, p2, _ in (pool if len(pool) <= 30 else rng.sample(pool, 30)):
        for _ in range(150):
            L1, L2 = [p1]+[rng.randrange(1<<M) for _ in range(N-1)], [p2]+[rng.randrange(1<<M) for _ in range(N-1)]
            if N >= 3 and not sat_gf2(r, N-1, L1[:-1], L2[:-1]):
                for fl in (1, 2, 3):
                    t1, t2 = list(L1), list(L2)
                    if fl & 1: t1[1] ^= 1
                    if fl & 2: t2[1] ^= 1
                    if sat_gf2(r, N-1, t1[:-1], t2[:-1]): L1, L2 = t1, t2; break
            if sat_gf2(r, N, L1, L2): continue
            is_d = sat_gf2(r, N-1, L1[:-1], L2[:-1])
            if N >= 3 and not is_d: continue
            deep += int(is_d); d = dpc(r*N, raw_ax(r, N, L1) + raw_ax(r, N, L2), 4)
            dh[d] = dh.get(d, 0) + 1; tested += 1
            if tested >= target: return tested, deep, dict(sorted(dh.items()))
    return tested, deep, dict(sorted(dh.items()))

def audit_f3(rng):
    pts3 = [(a,b,c) for a in range(3) for b in range(3) for c in range(3)]; ms3 = qmon(3)
    def ev3(cs):
        vs, gs = [], []
        for x in pts3:
            v, g = 0, [0, 0, 0]
            for c, m in zip(cs, ms3):
                if not c: continue
                if not m: v = (v + c) % 3
                elif len(m) == 1: v = (v + c*x[m[0]]) % 3; g[m[0]] = (g[m[0]] + c) % 3
                elif m[0] == m[1]: v = (v + c*x[m[0]]**2) % 3; g[m[0]] = (g[m[0]] + 2*c*x[m[0]]) % 3
                else: a, b = m; v = (v + c*x[a]*x[b]) % 3; g[a] = (g[a] + c*x[b]) % 3; g[b] = (g[b] + c*x[a]) % 3
            vs.append(v); gs.append(tuple(g))
        return vs, gs
    def qr3(cs):
        A = [[(2*cs[4+i])%3 if i==j else 0 for j in range(3)] for i in range(3)]
        A[0][1]=A[1][0]=cs[7]%3; A[0][2]=A[2][0]=cs[8]%3; A[1][2]=A[2][1]=cs[9]%3; rk = 0
        for col in range(3):
            piv = next((i for i in range(rk, 3) if A[i][col] % 3), -1)
            if piv < 0: continue
            A[rk], A[piv] = A[piv], A[rk]; inv = 1 if A[rk][col] == 1 else 2
            for i in range(3):
                if i != rk and A[i][col]: f = (A[i][col]*inv)%3; A[i] = [(A[i][j]-f*A[rk][j])%3 for j in range(3)]
            rk += 1
        return rk
    f3a, f3q, f3w = 0, 0, None
    for _ in range(8000):
        c1, c2 = [rng.randrange(3) for _ in range(10)], [rng.randrange(3) for _ in range(10)]
        v1, g1 = ev3(c1); v2, g2 = ev3(c2); cm = [i for i in range(27) if v1[i] == 0 and v2[i] == 0]
        if not cm or any((g1[i][a]*g2[i][b]-g1[i][b]*g2[i][a])%3 for i in cm for a,b in ((0,1),(0,2),(1,2))): continue
        p4 = [c1, c2, [(c1[k]+c2[k])%3 for k in range(10)], [(c1[k]+2*c2[k])%3 for k in range(10)]]
        if all(any(v == 0 and g != (0,0,0) for v, g in zip(*ev3(c))) for c in p4):
            f3a += 1
            if all(qr3(c) >= 2 for c in p4): f3q += 1; f3w = f3w or (c1, c2, len(cm))
    print(f"F_3 r=3 random 8000: nondeg_tf={f3a}, all_qrank>=2={f3q}, witness={f3w}")

def main():
    rng = random.Random(20260423)
    print("BENCH u^2+uv+v^2+t:", dpc(4, raw_ax(2, 2, [pmask(2, [(0,0),(0,1),(1,1)]), pmask(2, [()])]), 4))
    for r in (3, 4):
        ms = qmon(r); nsr, uq, um2, tfa, tfq, tfm2 = exhaustive_gf2(r)
        vh = {}; [vh.__setitem__(vc, vh.get(vc, 0) + 1) for _, _, vc in tfq]
        print(f"F_2 r={r}: reps={nsr}, unsat_q={len(uq)}, unsat_m2={um2}, tf_nd={len(tfa)}, tf_q={len(tfq)}, tf_m2={len(tfm2)}, |V0|_q={dict(sorted(vh.items()))}")
        d1 = {}; [d1.__setitem__(d, d1.get(d, 0) + 1) for d in (dpc(r, raw_ax(r, 1, [a]) + raw_ax(r, 1, [b]), 4) for a, b in uq)]
        print(f"  N=1 truly-quad UNSAT d_PC (r={r}): {dict(sorted(d1.items()))}")
        for tag, pool in (("truly_quad", tfq), ("all_m2", tfm2)):
            if not pool: continue
            print(f"  WITNESS r={r} [{tag}] (|V0|={pool[0][2]}): F1={fmt(pool[0][0],ms)} | F2={fmt(pool[0][1],ms)}")
            for N in ([2, 3] if r == 3 else [2]): print(f"  LIFTS r={r} [{tag}] N={N}:", audit_lifts(rng, r, N, pool, 40))
    f1_5, f2_5 = pmask(5, [(),(0,1),(2,3)]), pmask(5, [(1,),(2,),(3,),(0,0),(3,3),(0,1),(0,3),(1,2)])
    print("LIFTS r=5 [emb_all_m2] N=2:", audit_lifts(rng, 5, 2, [(f1_5, f2_5, 2)], 25))
    audit_f3(rng)
if __name__ == "__main__": main()
