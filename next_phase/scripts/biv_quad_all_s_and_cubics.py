#!/usr/bin/env python3
"""Run 20: Unconditional r=2 D=2 (all s>=1, zero-div tail) & D=3 cubic classification."""
import random

# --- Exact F_p bit-level PC engine (pure int, zero floats) ---
def poly_mul_rn(A, B, p, N):
    res = {}
    for (i1, j1), c1 in A.items():
        for (i2, j2), c2 in B.items():
            key = (i1 + i2, j1 + j2)
            vec = res.get(key)
            if vec is None:
                vec = [0] * N
                res[key] = vec
            for a in range(N):
                ca = c1[a]
                if not ca: continue
                for b in range(N - a):
                    cb = c2[b]
                    if cb: vec[a + b] = (vec[a + b] + ca * cb) % p
    return {k: v for k, v in res.items() if any(v)}

def expand_bit_axioms(F_list, p, N):
    """Expand F(x,y) = 0 mod t^N into bit-level F_p polynomials in S = F_p[v]/(v^p-v).
    Vars: 0..N-1 are x_0..x_{N-1}, N..2N-1 are y_0..y_{N-1}.
    Monomial represented as sorted tuple of (var, exp) with 1 <= exp < p.
    """
    n = 2 * N
    def mul_poly(P, Q):
        out = {}
        for m1, c1 in P.items():
            for m2, c2 in Q.items():
                d = dict(m1)
                for v, e in m2:
                    ne = d.get(v, 0) + e
                    while ne >= p:
                        ne = ne - p + 1
                    d[v] = ne
                m = tuple(sorted(d.items()))
                out[m] = (out.get(m, 0) + c1 * c2) % p
        return {m: c for m, c in out.items() if c}

    def add_poly(P, Q, scale=1):
        out = dict(P)
        for m, c in Q.items():
            v = (out.get(m, 0) + scale * c) % p
            if v: out[m] = v
            elif m in out: del out[m]
        return out

    # Precompute layers of x^i y^j up to degree 3
    def pow_layers(var_offset, deg):
        # layers[k] = poly of t^k in (sum v_j t^j)^deg
        cur = [{(): 1}] + [{} for _ in range(N - 1)]
        base = [{((var_offset + k, 1),): 1} for k in range(N)]
        for _ in range(deg):
            nxt = [{} for _ in range(N)]
            for a in range(N):
                if not cur[a]: continue
                for b in range(N - a):
                    if not base[b]: continue
                    prod = mul_poly(cur[a], base[b])
                    nxt[a + b] = add_poly(nxt[a + b], prod)
            cur = nxt
        return cur

    xp = [pow_layers(0, i) for i in range(4)]
    yp = [pow_layers(N, j) for j in range(4)]
    axioms = []
    for F in F_list:
        layers = [{} for _ in range(N)]
        for (i, j), coeff in F.items():
            # Multiply xp[i] * yp[j] * coeff
            xy = [{} for _ in range(N)]
            for a in range(N):
                if not xp[i][a]: continue
                for b in range(N - a):
                    if not yp[j][b]: continue
                    xy[a + b] = add_poly(xy[a + b], mul_poly(xp[i][a], yp[j][b]))
            for a in range(N):
                ca = coeff[a] % p
                if not ca: continue
                for b in range(N - a):
                    if xy[b]:
                        layers[a + b] = add_poly(layers[a + b], xy[b], ca)
        for L in layers:
            if L: axioms.append(L)
    return n, axioms

def mon_deg(m): return sum(e for _, e in m)

def pc_degree(n, axioms, p, max_d=5):
    """Exact dynamic F_p-PC refutation degree (returns d <= max_d or -1)."""
    if any(len(a) == 1 and () in a for a in axioms):
        return 0
    for d in range(1, max_d + 1):
        # Monomials up to deg d
        mons = [()]
        def gen(start, rem, cur):
            if rem == 0: return
            for v in range(start, n):
                for e in range(1, min(p - 1, rem) + 1):
                    nxt = cur + ((v, e),)
                    mons.append(nxt)
                    gen(v + 1, rem - e, nxt)
        gen(0, d, ())
        # Sort rev-deg so () is last (pivot on high deg first)
        mons.sort(key=lambda m: (mon_deg(m), m), reverse=True)
        idx = {m: i for i, m in enumerate(mons)}
        const_i = idx[()]
        pivots = {}  # col -> dict{col: val} (normalized pivot=1)
        queue = []

        def reduce_and_insert(poly):
            row = {}
            for m, c in poly.items():
                ci = idx.get(m)
                if ci is None: return False
                c %= p
                if c: row[ci] = c
            while row:
                lead = min(row)
                if lead in pivots:
                    fac = row[lead]
                    prow = pivots[lead]
                    for col, val in prow.items():
                        nv = (row.get(col, 0) - fac * val) % p
                        if nv: row[col] = nv
                        elif col in row: del row[col]
                else:
                    inv = pow(row[lead], p - 2, p)
                    row = {col: (val * inv) % p for col, val in row.items()}
                    pivots[lead] = row
                    if lead == const_i:
                        return True
                    queue.append(row)
                    return False
            return False

        for ax in axioms:
            if max((mon_deg(m) for m in ax), default=0) <= d:
                if reduce_and_insert(ax): return d
        qpos = 0
        while qpos < len(queue):
            row = queue[qpos]; qpos += 1
            poly = {mons[c]: v for c, v in row.items()}
            if max(mon_deg(m) for m in poly) >= d:
                continue
            for v in range(n):
                mp = {}
                ok = True
                for m, c in poly.items():
                    md = dict(m)
                    ne = md.get(v, 0) + 1
                    if ne >= p: ne = 1
                    md[v] = ne
                    nm = tuple(sorted(md.items()))
                    if mon_deg(nm) > d: ok = False; break
                    mp[nm] = (mp.get(nm, 0) + c) % p
                if not ok: continue
                mp = {m: c for m, c in mp.items() if c}
                if mp and reduce_and_insert(mp): return d
    return -1

def is_sat_rn(F_list, p, N):
    """Exact brute-force SAT check over (F_p[t]/(t^N))^2 via Hensel tree."""
    def eval_mod(x_digs, y_digs, k):
        # Evaluate all F mod t^k (only need layer k-1 if previous vanished)
        xp = [[1] + [0]*(k-1)]
        yp = [[1] + [0]*(k-1)]
        for _ in range(3):
            nx = [0]*k; ny = [0]*k
            for a in range(k):
                for b in range(k - a):
                    nx[a+b] = (nx[a+b] + xp[-1][a] * x_digs[b]) % p
                    ny[a+b] = (ny[a+b] + yp[-1][a] * y_digs[b]) % p
            xp.append(nx); yp.append(ny)
        for F in F_list:
            val = 0
            for (i, j), coeff in F.items():
                for a in range(k):
                    ca = coeff[a] % p
                    if not ca: continue
                    for b in range(k - a):
                        c2 = xp[i][b]
                        if not c2: continue
                        val = (val + ca * c2 * yp[j][k - 1 - a - b]) % p
            if val != 0: return False
        return True

    stack = [([], [])]
    while stack:
        xd, yd = stack.pop()
        k = len(xd) + 1
        for a in range(p):
            for b in range(p):
                nx = xd + [a]; ny = yd + [b]
                if eval_mod(nx, ny, k):
                    if k == N: return True
                    stack.append((nx, ny))
    return False

# --- PART 1: Adversarial D=2, s>=2 Zero-Divisor Tail (t^v | L1(x), including v > N/2) ---
print("=== PART 1: D=2, s>=2 Zero-Divisor Tail Audit ===")
rng = random.Random(20260420)
def rvec(p, N, v0=0):
    return [0]*v0 + [rng.randrange(p) for _ in range(N - v0)]

for p, N_list, trials in [(2, [3, 4, 5], 60), (3, [2, 3], 25)]:
    for N in N_list:
        unsat = 0; deep = 0; hist = {}
        for _ in range(trials * 4):
            if unsat >= trials: break
            v = rng.randint(1, N - 1)  # covers v <= N/2 and v > N/2!
            # E1: quadratic with arbitrary y^2 coeff; E2: t^v * (a*x+b)*y + Q2(x)
            E1 = {(0,2): rvec(p, N), (1,1): rvec(p, N), (0,1): rvec(p, N),
                  (2,0): rvec(p, N), (1,0): rvec(p, N), (0,0): rvec(p, N)}
            E2 = {(1,1): rvec(p, N, v), (0,1): rvec(p, N, v),
                  (2,0): rvec(p, N), (1,0): rvec(p, N), (0,0): rvec(p, N)}
            sysF = [E1, E2]
            if rng.randrange(2):  # s=3: add c3*y + Q3(x) or univariate
                E3 = {(0,1): rvec(p, N, rng.randint(0, N-1)),
                      (2,0): rvec(p, N), (1,0): rvec(p, N), (0,0): rvec(p, N)}
                sysF.append(E3)
            if not is_sat_rn(sysF, p, N):
                unsat += 1
                if is_sat_rn([{k: c[:N-1] for k, c in F.items()} for F in sysF], p, N - 1):
                    deep += 1
                n, ax = expand_bit_axioms(sysF, p, N)
                d = pc_degree(n, ax, p, max_d=(4 if p == 2 else 5))
                hist[d] = hist.get(d, 0) + 1
        print(f"F_{p}, N={N}: unsat={unsat}, deep={deep}, d_PC_hist={dict(sorted(hist.items()))}")

# --- PART 2: Exhaustive Classification of All-Singular Cubic Bases over F_2 & F_3 ---
print("\n=== PART 2: Exhaustive Cubic Base Classification (F_2 & F_3) ===")
MONS3 = [(i, j) for i in range(4) for j in range(4 - i)]
def classify_cubics(p):
    pts = [(x, y) for x in range(p) for y in range(p)]
    # Precompute eval of F, Fx, Fy for each monomial at each point
    ev = [[(pow(x, i, p) * pow(y, j, p)) % p for x, y in pts] for i, j in MONS3]
    ex = [[(i * pow(x, i - 1, p) * pow(y, j, p)) % p if i > 0 else 0 for x, y in pts] for i, j in MONS3]
    ey = [[(j * pow(x, i, p) * pow(y, j - 1, p)) % p if j > 0 else 0 for x, y in pts] for i, j in MONS3]
    total = p ** len(MONS3)
    by_roots = {}
    multi_bases = []
    for code in range(total):
        c = []; tmp = code
        for _ in range(10): c.append(tmp % p); tmp //= p
        roots = []; ok = True
        for pid in range(len(pts)):
            val = sum(c[m] * ev[m][pid] for m in range(10)) % p
            if val == 0:
                dx = sum(c[m] * ex[m][pid] for m in range(10)) % p
                dy = sum(c[m] * ey[m][pid] for m in range(10)) % p
                if dx != 0 or dy != 0: ok = False; break
                roots.append(pts[pid])
        if ok:
            k = len(roots)
            by_roots[k] = by_roots.get(k, 0) + 1
            if k >= 2: multi_bases.append((tuple(c), roots))
    print(f"F_{p} all-singular cubics ({sum(by_roots.values())}/{total}): root_counts={dict(sorted(by_roots.items()))}")
    return multi_bases

m2 = classify_cubics(2)
m3 = classify_cubics(3)

def fmt_poly(c):
    terms = []
    for k, (i, j) in enumerate(MONS3):
        if c[k]:
            s = ("" if (c[k] == 1 and (i or j)) else str(c[k]))
            if i: s += f"x^{i}" if i > 1 else "x"
            if j: s += f"y^{j}" if j > 1 else "y"
            terms.append(s)
    return " + ".join(terms) if terms else "0"

# Check algebraic factorization of ALL 29 multi-root F_2 cubics
print("\nF_2 multi-root all-singular cubics (all 29):")
for k_cnt in [2, 3, 4]:
    sub = [(c, r) for c, r in m2 if len(r) == k_cnt]
    print(f"  #roots={k_cnt} ({len(sub)}): sample = {[fmt_poly(c) for c, _ in sub[:6]]}")

# Verify: over F_3, check whether EVERY multi-root all-singular cubic is reducible / non-reduced
# Group F_3 multi-root cubics by #roots and test if divisible by a line L over F_3
lines3 = []
for a in range(3):
    for b in range(3):
        if a == 0 and b == 0: continue
        for d in range(3):
            # canonicalize first nonzero (a,b) to 1
            if (a == 1) or (a == 0 and b == 1):
                lines3.append((a, b, d))

def is_div_by_line(c, p, lines):
    # Check if F(x,y) vanishes identically as polynomial on L=0 (substitute y or x)
    # Use polynomial identity in F_p[u] of degree <= 3 (check degree-3 coeff too!)
    for a, b, d in lines:
        # a*x + b*y + d = 0
        # If b != 0: y = (-a*x - d)/b mod p; compute coeffs of x^0..x^3
        poly = [0, 0, 0, 0]
        if b != 0:
            ib = pow(b, p - 2, p)
            m = (-a * ib) % p; q = (-d * ib) % p
            for k, (i, j) in enumerate(MONS3):
                if not c[k]: continue
                # c[k] * x^i * (m*x + q)^j
                bp = [1]
                for _ in range(j):
                    nb = [0]*(len(bp)+1)
                    for idx2, v2 in enumerate(bp):
                        nb[idx2] = (nb[idx2] + v2 * q) % p
                        nb[idx2+1] = (nb[idx2+1] + v2 * m) % p
                    bp = nb
                for idx2, v2 in enumerate(bp):
                    poly[i + idx2] = (poly[i + idx2] + c[k] * v2) % p
        else:
            ia = pow(a, p - 2, p)
            x0 = (-d * ia) % p
            for k, (i, j) in enumerate(MONS3):
                if not c[k]: continue
                poly[j] = (poly[j] + c[k] * pow(x0, i, p)) % p
        if not any(poly):
            return (a, b, d)
    return None

lines2 = [(1,0,0),(1,0,1),(0,1,0),(0,1,1),(1,1,0),(1,1,1)]
for name, p, mb, lns in [("F_2", 2, m2, lines2), ("F_3", 3, m3, lines3)]:
    nodiv = [c for c, r in mb if any(c) and is_div_by_line(c, p, lns) is None]
    print(f"{name}: non-zero multi-root cubics NOT divisible by an F_{p}-line: {len(nodiv)}/{sum(1 for c,_ in mb if any(c))}")

# --- PART 3: Deep Audit on 3-Node Triangle xy(x+y+1) and 2-Root L^2 M over F_2[t]/(t^N) ---
print("\n=== PART 3: Deep Cubic Lifts (Triangle xy(x+y+1) & Double-Line L^2 M) ===")
tri = {(1,1): 1, (2,1): 1, (1,2): 1}  # xy(x+y+1) mod 2
dbl = {(2,1): 1, (2,0): 1}            # x^2(y+1) mod 2
for label, base in [("Triangle xy(x+y+1)", tri), ("DoubleLine x^2(y+1)", dbl), ("Frob x^2+y^3?", {(2,0):1,(0,3):1})]:
    for N in [2, 3, 4]:
        unsat = 0; deep = 0; hist = {}
        for _ in range(300):
            if unsat >= 40: break
            F = {}
            for m in MONS3:
                vec = [base.get(m, 0)] + [rng.randrange(2) for _ in range(N - 1)]
                if any(vec): F[m] = vec
            if not is_sat_rn([F], 2, N):
                unsat += 1
                if is_sat_rn([{k: v[:N-1] for k, v in F.items()}], 2, N - 1):
                    deep += 1
                n, ax = expand_bit_axioms([F], 2, N)
                d = pc_degree(n, ax, 2, max_d=4)
                hist[d] = hist.get(d, 0) + 1
        print(f"  {label} N={N}: unsat={unsat}, deep={deep}, d_PC={dict(sorted(hist.items()))}")
