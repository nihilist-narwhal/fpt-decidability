import random
from itertools import combinations, product

def expand_axioms(terms, r, N, p):
    axs = [dict() for _ in range(N)]
    for cpoly, mon in terms:
        if not mon:
            for k, c in enumerate(cpoly):
                if k < N and c % p: axs[k][()] = (axs[k].get((), 0) + c) % p
            continue
        cur = [(0, ())]
        for v in mon:
            cur = [(dt + j, tup + (v * N + j,)) for dt, tup in cur for j in range(N - dt)]
        for k, c in enumerate(cpoly):
            if c % p:
                for dt, tup in cur:
                    if k + dt < N:
                        key = tuple(sorted(tup))
                        axs[k + dt][key] = (axs[k + dt].get(key, 0) + c) % p
    return [{k: v for k, v in a.items() if v} for a in axs]

def reduce_mon(mon, p):
    cnt = {}
    for v in mon: cnt[v] = cnt.get(v, 0) + 1
    out = []
    for v in sorted(cnt):
        c = cnt[v]
        while c >= p: c = c - p + 1
        out.extend([v] * c)
    return tuple(out)
def pc_deg_f2(raw_axioms, n, max_d):
    for d in range(max_d + 1):
        mons = [()] + [m for k in range(1, d + 1) for m in combinations(range(n), k)]
        idx = {m: i for i, m in enumerate(mons)}
        piv, q = {}, []
        def add(mask):
            while mask:
                b = mask.bit_length() - 1
                if b in piv: mask ^= piv[b]
                else: piv[b] = mask; q.append((mask, b)); return b == 0
            return False
        for ax in raw_axioms:
            if not ax or max(len(k) for k in ax) > d: continue
            m = 0
            for k, v in ax.items():
                if v & 1: m ^= 1 << idx[tuple(sorted(set(k)))]
            if add(m): return d
        qi = 0
        while qi < len(q):
            vec, top = q[qi]; qi += 1
            if len(mons[top]) == d: continue
            bits, tmp = [], vec
            while tmp:
                lsb = tmp & -tmp; bits.append(lsb.bit_length() - 1); tmp ^= lsb
            for v in range(n):
                nm, ok = 0, True
                for b in bits:
                    m = mons[b]
                    if v in m: nm ^= 1 << b
                    elif len(m) + 1 <= d: nm ^= 1 << idx[tuple(sorted(m + (v,)))]
                    else: ok = False; break
                if ok and nm and add(nm): return d
    return -1
def pc_deg_fp(raw_axioms, n, p, max_d):
    for d in range(max_d + 1):
        piv, q = {}, []
        def add(poly):
            r = {k: v % p for k, v in poly.items() if v % p}
            while r:
                ld = max(r, key=lambda m: (len(m), m))
                if ld in piv:
                    pv, f = piv[ld], r[ld]
                    for k, val in pv.items():
                        nv = (r.get(k, 0) - f * val) % p
                        if nv: r[k] = nv
                        else: r.pop(k, None)
                else:
                    inv = pow(r[ld], p - 2, p)
                    r = {k: (v * inv) % p for k, v in r.items()}
                    piv[ld] = r; q.append((r, len(ld))); return ld == ()
            return False
        for ax in raw_axioms:
            if not ax or max(len(k) for k in ax) > d: continue
            red = {}
            for k, v in ax.items():
                rk = reduce_mon(k, p); red[rk] = (red.get(rk, 0) + v) % p
            if add(red): return d
        qi = 0
        while qi < len(q):
            poly, deg = q[qi]; qi += 1
            if deg >= d: continue
            for v in range(n):
                np = {}
                for k, val in poly.items():
                    rk = reduce_mon(k + (v,), p); np[rk] = (np.get(rk, 0) + val) % p
                if add(np): return d
    return -1

def is_sat_rn(sys_terms, r, N, p):
    axs = [a for t in sys_terms for a in expand_axioms(t, r, N, p) if a]
    for asn in product(range(p), repeat=r * N):
        if all(sum(c * (0 if any(asn[v] == 0 for v in m) else (1 if p == 2 else pow(2, sum(asn[v] == 2 for v in m), 3))) for m, c in ax.items()) % p == 0 for ax in axs):
            return True
    return False
def part1_verify():
    print("=== PART 1: ALL-DIM QUADRATIC HYPERSURFACE CEILING (Thm 1: d_PC <= p+1) ===")
    d2 = pc_deg_f2(expand_axioms([([1],(0,0)),([1],(0,1)),([1],(1,1)),([0,1],())], 2, 2, 2), 4, 4)
    d3 = pc_deg_fp(expand_axioms([([1],(0,0)),([1],(1,1)),([0,1],())], 2, 2, 3), 4, 3, 5)
    print(f"Tight witnesses: p=2 (u^2+uv+v^2+t) d_PC={d2}; p=3 (u^2+v^2+t) d_PC={d3}")
    assert d2 == 3 and d3 == 4
    rng = random.Random(202601)
    def apply_agl(terms, r, p):
        while True:
            A = [[rng.randrange(p) for _ in range(r)] for _ in range(r)]
            M, rk = [row[:] for row in A], 0
            for c in range(r):
                pv = next((i for i in range(rk, r) if M[i][c] % p), None)
                if pv is None: break
                M[rk], M[pv] = M[pv], M[rk]; inv = pow(M[rk][c], p - 2, p)
                for i in range(rk + 1, r):
                    f = (M[i][c] * inv) % p
                    for j in range(c, r): M[i][j] = (M[i][j] - f * M[rk][j]) % p
                rk += 1
            if rk == r: break
        b, acc = [rng.randrange(p) for _ in range(r)], {}
        for cp, mon in terms:
            cur = {(): 1}
            for v in mon:
                nxt = {}
                for k, cv in cur.items():
                    if b[v]: nxt[k] = (nxt.get(k, 0) + cv * b[v]) % p
                    for j in range(r):
                        if A[v][j]: nk = tuple(sorted(k + (j,))); nxt[nk] = (nxt.get(nk, 0) + cv * A[v][j]) % p
                cur = {k: v for k, v in nxt.items() if v}
            for m2, cm in cur.items():
                arr = acc.setdefault(m2, [0] * len(cp))
                for k, c in enumerate(cp): arr[k] = (arr[k] + c * cm) % p
        return [(v, k) for k, v in acc.items() if any(v)]
    for p, cfgs in [(2, [(3,2,18),(3,3,12),(4,2,12),(4,3,6),(5,2,8)]), (3, [(3,2,12),(4,2,6)])]:
        bases = ([[([1],(0,0)),([1],(0,1)),([1],(1,1))],[([1],(0,0))],[([1],(0,0)),([1],(0,)),([1],())]]
                 if p == 2 else [[([1],(0,0)),([1],(1,1))],[([1],(0,0))],[([1],(0,0)),([1],())]])
        for r, N, tr in cfgs:
            mons = [()] + [(i,) for i in range(r)] + [(i,j) for i in range(r) for j in range(i,r)]
            mx, cnt = 0, 0
            for _ in range(tr * 8):
                if cnt >= tr: break
                base = [([c[0]] + [0]*(N-1), m) for c, m in rng.choice(bases)]
                tail = [([0]+[rng.randrange(p) for _ in range(N-1)], m) for m in mons]
                axs = expand_axioms(apply_agl(base + tail, r, p), r, N, p)
                d = pc_deg_f2(axs, r*N, p+1) if p == 2 else pc_deg_fp(axs, r*N, p, p+1)
                if d >= 0: cnt += 1; mx = max(mx, d); assert d <= p + 1
            print(f"  p={p} r={r} N={N}: {cnt} UNSAT AGL-mixed quadratics, max d_PC={mx} <= {p+1}")
def part2_cubics():
    print("\n=== PART 2: CUBIC SURFACES (r=3, s=1, D=3) OVER F_2 AND F_3 ===")
    mons = [()] + [(i,) for i in range(3)] + [(i,j) for i in range(3) for j in range(i,3)] + [(i,j,k) for i in range(3) for j in range(i,3) for k in range(j,3)]
    pts = list(product((0,1), repeat=3))
    def erow(pt, drv=-1):
        row = 0
        for i, m in enumerate(mons):
            if drv == -1: v = int(all(pt[x] for x in m))
            else: c = m.count(drv); v = int((c & 1) and (pt[drv] if c >= 2 else 1) and all(pt[x] for x in m if x != drv))
            if v: row |= 1 << i
        return row
    vrows, drows = [erow(p) for p in pts], [[erow(p, d) for d in range(3)] for p in pts]
    by_sz, nonpl, samp = {k: 0 for k in range(9)}, [], {}
    for mask in range(256):
        eqs, sz = [], 0
        for pi in range(8):
            if (mask >> pi) & 1: sz += 1; eqs += [vrows[pi]] + drows[pi]
            else: eqs.append(vrows[pi] | (1 << 20))
        piv, ok = {}, True
        for e in eqs:
            cur = e
            while cur & ((1 << 20) - 1):
                b = (cur & ((1 << 20) - 1)).bit_length() - 1
                if b in piv: cur ^= piv[b]
                else: piv[b] = cur; break
            else:
                if cur >> 20: ok = False; break
        if not ok: continue
        sols = 1 << (20 - len(piv)); by_sz[sz] += sols
        if sz not in samp:
            sol = 0
            for b in sorted(piv):
                if ((piv[b] >> 20) ^ ((piv[b] & sol).bit_count() & 1)): sol |= 1 << b
            samp[sz] = (mask, sol)
        if 2 <= sz <= 7:
            vp = [pts[pi] for pi in range(8) if (mask >> pi) & 1]
            if not any(all(((a*x+b*y+c*z+d) & 1) == 0 for x,y,z in vp) for a,b,c,d in product((0,1), repeat=4) if (a,b,c) != (0,0,0)):
                nonpl.append((sz, sols))
    print(f"F_2 EXHAUSTIVE (2^20): all-singular={sum(by_sz.values())}, by |V_0|={by_sz}")
    print(f"  Non-planar multi-root subsets: {len(nonpl)} (sz4={sum(1 for s,_ in nonpl if s==4)}, sz6={sum(1 for s,_ in nonpl if s==6)})")
    n3_f2 = [([1],m) for m in ((0,0,0),(1,1,1),(2,2,2),(0,1,1),(0,2,2),(1,2,2),(0,1,2))]
    assert [p for p in pts if sum(p[a]&p[b]&p[c] for _,(a,b,c) in n3_f2) % 2 == 0] == [(0,0,0)]
    for N in (2, 3): print(f"  F_2 N_3 + t^{N-1} (N={N}): exact d_PC={pc_deg_f2(expand_axioms(n3_f2+[([0]*(N-1)+[1],())],3,N,2),3*N,5)}")
    n3_f3 = [([1],(0,0,0)),([1],(1,1,1)),([1],(2,2,2)),([2],(0,0,2)),([1],(0,2,2)),([2],(0,1,1)),([2],(1,2,2))]
    assert [p for p in product(range(3),repeat=3) if sum(c[0]*p[a]*p[b]*p[k] for c,(a,b,k) in n3_f3)%3==0] == [(0,0,0)]
    print(f"  F_3 N_3 + t (N=2): exact d_PC={pc_deg_fp(expand_axioms(n3_f3+[([0,1],())],3,2,3),6,3,6)}")
    rng = random.Random(202602)
    for sz in (1, 2, 3, 4, 6):
        _, sol = samp[sz]; base = [([1,0,0], mons[i]) for i in range(20) if (sol >> i) & 1]
        unsat, deep, mx = 0, 0, 0
        for _ in range(40):
            F = base + [([0,1,0],())] * rng.randrange(2) + [([0,rng.randrange(2),rng.randrange(2)],m) for m in mons if rng.randrange(5)==0]
            if not is_sat_rn([F], 3, 3, 2):
                unsat += 1; mx = max(mx, pc_deg_f2(expand_axioms(F, 3, 3, 2), 9, 4))
                if is_sat_rn([[(c[:2],m) for c,m in F]], 3, 2, 2): deep += 1
        print(f"  F_2 cubic |V_0|={sz} (N=3 lifts): UNSAT={unsat}, deep={deep}, max d_PC={mx}")
def part3_quad_pairs():
    print("\n=== PART 3: PAIRS OF QUADRATIC SURFACES (r=3, s=2, D=2) OVER F_2[t]/(t^N) ===")
    rng = random.Random(202603)
    qm = [()] + [(i,) for i in range(3)] + [(i,j) for i in range(3) for j in range(i,3)]
    rt = lambda N: [([0]+[rng.randrange(2) for _ in range(N-1)], m) for m in qm if rng.randrange(3)==0]
    fams = {
        "aniso_conic_pair": lambda N: ([([1]+[0]*(N-1),m) for m in ((0,0),(0,1),(1,1))]+rt(N), [([1]+[0]*(N-1),m) for m in ((1,1),(1,2),(2,2))]+rt(N)),
        "double_plane_zd":  lambda N: ([([1]+[0]*(N-1),(0,0))]+rt(N), [([1]+[0]*(N-1),(1,1))]+rt(N)),
        "singular_pencil":  lambda N: ([([1]+[0]*(N-1),(0,1)),([1]+[0]*(N-1),(2,2))]+rt(N), [([1]+[0]*(N-1),(0,1)),([1]+[0]*(N-1),(0,0)),([1]+[0]*(N-1),(1,1))]+rt(N)),
        "zd_chain_3var":    lambda N: ([([1]+[0]*(N-1),(0,0)),([0,1]+[0]*(N-2),(1,)),([0,1]+[0]*(N-2),(2,2))]+rt(N), [([1]+[0]*(N-1),(1,1)),([0,1]+[0]*(N-2),(2,)),([0,1]+[0]*(N-2),(0,2))]+rt(N)),
        "cyc3_2eq_proj":    lambda N: ([([1]+[0]*(N-1),(0,0)),([1]+[0]*(N-1),(1,1)),([0,1]+[0]*(N-2),(1,2))]+rt(N), [([1]+[0]*(N-1),(1,1)),([1]+[0]*(N-1),(2,2)),([0,1]+[0]*(N-2),(0,2))]+rt(N)),
        "random_pair":      lambda N: ([([rng.randrange(2) for _ in range(N)],m) for m in qm if rng.randrange(2)], [([rng.randrange(2) for _ in range(N)],m) for m in qm if rng.randrange(2)]),
    }
    for N, maxd, tr in [(2, 5, 40), (3, 5, 35), (4, 4, 20)]:
        print(f"--- N={N} (n={3*N} vars) ---")
        for name, gen in fams.items():
            unsat, deep, dist = 0, 0, {}
            for _ in range(tr * 10):
                if unsat >= tr: break
                F1, F2 = gen(N)
                if is_sat_rn([F1, F2], 3, N, 2): continue
                unsat += 1
                if is_sat_rn([[(c[:N-1],m) for c,m in F1],[(c[:N-1],m) for c,m in F2]], 3, N-1, 2): deep += 1
                d = pc_deg_f2(expand_axioms(F1, 3, N, 2) + expand_axioms(F2, 3, N, 2), 3*N, maxd)
                dist[d] = dist.get(d, 0) + 1
            print(f"  {name:18s}: UNSAT={unsat:2d}, deep={deep:2d}, d_PC_dist={dict(sorted(dist.items()))}")
if __name__ == "__main__":
    part1_verify(); part2_cubics(); part3_quad_pairs()
