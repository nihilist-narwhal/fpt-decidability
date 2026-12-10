#!/usr/bin/env python3
"""
Swarm Run 13: Decisive Fixed-(r, D) Scaling Audit over R_N = F_2[t]/(t^N)
==========================================================================
Master zero-float, pure-int verification script covering all 3 targets:
  - Target 1: Bivariate (r=2) PC ceiling vs. break, exact Sylvester Bezout identity
              A*F1 + B*F2 = Res_y(F1,F2), minimal (r=2,D=2,N=2) d_PC=3 witness W_BIV2_MIN,
              and 1,000+ random/common-factor/high-D bivariate audit (N=2..6).
  - Target 2: Strictly fixed-(r, D) growth tests across N=2..5 (Rand, ConvAS, NLFSR-Trap,
              FrobSingJac, BitExt w^2+w=t*u, W2 trajectory, convolutional degree growth).
  - Target 3: 7x7 Pfaffian (m=3, pure D=2, N=2) decisive test: unitriangular collapse (d_PC=3),
              generic rank-6-everywhere degree-3 Pfaffian with ZERO deg<=2 left kernel
              refuting in dynamic PC degree d_PC=4 (both affine & quadratic b(w)).

Run with: python3 -u -W error /tmp/opencode/swarm_run13/dpc_fixed_rd_growth_or_ceiling.py
"""
import itertools
import random
import time

# =============================================================================
# 1. Exact Pure-Int Bitmask F_2-PC Engine
# =============================================================================

def build_mono_tables(n, max_d):
    monos = []
    for d in range(max_d + 1):
        for comb in itertools.combinations(range(n), d):
            m = 0
            for v in comb:
                m |= (1 << v)
            monos.append(m)
    m2i = {m: i for i, m in enumerate(monos)}
    deg_end = []
    idx = 0
    for d in range(max_d + 1):
        cnt = 1
        for k in range(1, d + 1):
            cnt = cnt * (n - k + 1) // k
        idx += cnt
        deg_end.append(idx)
    return monos, m2i, deg_end


def poly_from_terms(terms, m2i):
    vec = 0
    for m in terms:
        vec ^= (1 << m2i[m])
    return vec


def pc_refutes_at_deg(n, axioms_masks, D):
    monos, m2i, deg_end = build_mono_tables(n, D)
    basis = {}
    queue = []

    def insert(vec):
        while vec:
            p = vec.bit_length() - 1
            if p in basis:
                vec ^= basis[p]
            else:
                basis[p] = vec
                if p == 0:
                    return True
                if p < deg_end[D - 1]:
                    queue.append(vec)
                return False
        return False

    for ax in axioms_masks:
        if not ax:
            continue
        if max(m.bit_count() for m in ax) > D:
            continue
        if insert(poly_from_terms(ax, m2i)):
            return True

    n_low = deg_end[D - 1]
    mul_idx = [[0] * n_low for _ in range(n)]
    for v in range(n):
        vbit = 1 << v
        row = mul_idx[v]
        for i in range(n_low):
            row[i] = m2i[monos[i] | vbit]

    q_head = 0
    while q_head < len(queue):
        vec = queue[q_head]
        q_head += 1
        bits = []
        tmp = vec
        while tmp:
            lsb = tmp & -tmp
            bits.append(lsb.bit_length() - 1)
            tmp ^= lsb
        for v in range(n):
            row = mul_idx[v]
            nvec = 0
            for b in bits:
                nvec ^= (1 << row[b])
            if insert(nvec):
                return True
    return False


def exact_pc_degree(n, axioms_masks, max_d=5):
    for ax in axioms_masks:
        if ax == {0}:
            return 0
    for D in range(1, max_d + 1):
        if pc_refutes_at_deg(n, axioms_masks, D):
            return D
    return -1


# =============================================================================
# 2. Ring R_N = F_2[t]/(t^N) Arithmetic, Bit-Level Expansion & Hensel Profile
# =============================================================================

def simplify_ring_poly(terms, N):
    acc = set()
    for t_pow, exps in terms:
        if t_pow >= N:
            continue
        key = (t_pow, exps)
        if key in acc:
            acc.remove(key)
        else:
            acc.add(key)
    return list(acc)


def mul_ring_polys(p1, p2, r, N):
    out = set()
    for t1, e1 in p1:
        for t2, e2 in p2:
            tp = t1 + t2
            if tp >= N:
                continue
            ne = tuple(e1[i] + e2[i] for i in range(r))
            key = (tp, ne)
            if key in out:
                out.remove(key)
            else:
                out.add(key)
    return list(out)


def add_ring_polys(p1, p2, N):
    return simplify_ring_poly(p1 + p2, N)


def var_poly(r, j, t_pow=0):
    e = [0] * r
    e[j] = 1
    return [(t_pow, tuple(e))]


def const_poly(r, t_pow=0):
    return [(t_pow, (0,) * r)]


def poly_ring_deg(poly):
    return max((sum(ex) for _, ex in poly), default=-1)


def expand_ring_mono(r, N, mono_exps):
    res = [set() for _ in range(N)]
    res[0].add(0)
    for j, e in enumerate(mono_exps):
        if e == 0:
            continue
        base_v = j * N
        bit = 0
        rem = e
        while rem:
            if rem & 1:
                step = 1 << bit
                new_res = [set() for _ in range(N)]
                for a in range(N):
                    if not res[a]:
                        continue
                    k = 0
                    while a + k * step < N:
                        vbit = 1 << (base_v + k)
                        tgt = new_res[a + k * step]
                        for m in res[a]:
                            nm = m | vbit
                            if nm in tgt:
                                tgt.remove(nm)
                            else:
                                tgt.add(nm)
                        k += 1
                res = new_res
            rem >>= 1
            bit += 1
    return res


def expand_ring_system(r, N, polys_ring):
    axioms = []
    max_bd = 0
    mono_cache = {}
    for poly in polys_ring:
        layers = [set() for _ in range(N)]
        for t_pow, exps in poly:
            if t_pow >= N:
                continue
            if exps not in mono_cache:
                mono_cache[exps] = expand_ring_mono(r, N, exps)
            exp_layers = mono_cache[exps]
            for a in range(N - t_pow):
                if exp_layers[a]:
                    layers[a + t_pow].symmetric_difference_update(exp_layers[a])
        for lay in layers:
            if lay:
                axioms.append(lay)
                d = max(m.bit_count() for m in lay)
                if d > max_bd:
                    max_bd = d
    return axioms, max_bd


def eval_bool_poly(poly, assign_mask):
    val = 0
    for m in poly:
        if (assign_mask & m) == m:
            val ^= 1
    return val


def is_unsat_bruteforce(n, axioms):
    for a in range(1 << n):
        ok = True
        for ax in axioms:
            if eval_bool_poly(ax, a):
                ok = False
                break
        if ok:
            return False
    return True


def hensel_profile_ring(r, N, polys_ring, max_branch=4096):
    layers_by_k = [[] for _ in range(N)]
    mono_cache = {}
    for poly in polys_ring:
        layers = [set() for _ in range(N)]
        for t_pow, exps in poly:
            if t_pow >= N:
                continue
            if exps not in mono_cache:
                mono_cache[exps] = expand_ring_mono(r, N, exps)
            exp_layers = mono_cache[exps]
            for a in range(N - t_pow):
                if exp_layers[a]:
                    layers[a + t_pow].symmetric_difference_update(exp_layers[a])
        for k in range(N):
            if layers[k]:
                layers_by_k[k].append(layers[k])

    sols = [0]
    prof = []
    for k in range(N):
        next_sols = []
        eqs = layers_by_k[k]
        for s in sols:
            for bits in range(1 << r):
                cand = s
                for j in range(r):
                    if (bits >> j) & 1:
                        cand |= (1 << (j * N + k))
                ok = True
                for eq in eqs:
                    if eval_bool_poly(eq, cand):
                        ok = False
                        break
                if ok:
                    next_sols.append(cand)
                    if len(next_sols) > max_branch:
                        return prof, True
        sols = next_sols
        prof.append(len(sols))
        if not sols:
            prof.extend([0] * (N - 1 - k))
            break
    return prof, False


def random_ring_poly(rng, r, D, N, zero_t0_prob=0, density_num=1, density_den=2):
    monos = []
    def gen(idx, rem, cur):
        if idx == r:
            monos.append(tuple(cur))
            return
        for e in range(rem + 1):
            cur.append(e)
            gen(idx + 1, rem - e, cur)
            cur.pop()
    gen(0, D, [])
    terms = []
    for exps in monos:
        for tp in range(N):
            if tp == 0 and zero_t0_prob > 0 and rng.randrange(100) < zero_t0_prob:
                continue
            if rng.randrange(density_den) < density_num:
                terms.append((tp, exps))
    return terms


def make_scyc3(u1, u2, u3, r, N, rhs_t_pow):
    eqs = []
    us = [u1, u2, u3]
    for i in range(3):
        a, b, c = us[i], us[(i + 1) % 3], us[(i + 2) % 3]
        p = mul_ring_polys(a, b, r, N)
        c2 = mul_ring_polys(c, c, r, N)
        tc2 = [(tp + 1, ex) for tp, ex in c2 if tp + 1 < N]
        p = add_ring_polys(p, tc2, N)
        p = add_ring_polys(p, const_poly(r, rhs_t_pow), N)
        eqs.append(p)
    return eqs


# =============================================================================
# 3. Exact Sylvester Bezout Identity A*F1 + B*F2 = Res_y(F1, F2) over R_N[x,y]
# =============================================================================

def rn_mul(a, b, N):
    res = 0
    mask = (1 << N) - 1
    while b:
        lsb = b & -b
        res ^= (a << (lsb.bit_length() - 1))
        b ^= lsb
    return res & mask


def polyx_add(p, q):
    L = max(len(p), len(q))
    out = [0] * L
    for i in range(len(p)):
        out[i] ^= p[i]
    for i in range(len(q)):
        out[i] ^= q[i]
    while out and out[-1] == 0:
        out.pop()
    return out


def polyx_mul(p, q, N):
    if not p or not q:
        return []
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            if b == 0:
                continue
            out[i + j] ^= rn_mul(a, b, N)
    while out and out[-1] == 0:
        out.pop()
    return out


def det_polyx_mat(mat, N):
    m = len(mat)
    if m == 0:
        return [1]
    memo = {0: [1]}
    for row in range(m):
        new_memo = {}
        for col_mask, val in memo.items():
            for col in range(m):
                if (col_mask >> col) & 1:
                    continue
                entry = mat[row][col]
                if not entry:
                    continue
                prod = polyx_mul(val, entry, N)
                if not prod:
                    continue
                nm = col_mask | (1 << col)
                if nm in new_memo:
                    new_memo[nm] = polyx_add(new_memo[nm], prod)
                else:
                    new_memo[nm] = prod
        memo = {k: v for k, v in new_memo.items() if v}
    return memo.get((1 << m) - 1, [])


def polyx_to_bivar(polyx, ey):
    terms = []
    for ex, coeff in enumerate(polyx):
        c = coeff
        tp = 0
        while c:
            if c & 1:
                terms.append((tp, (ex, ey)))
            c >>= 1
            tp += 1
    return terms


def sylvester_bezout_bivar(F1, F2, N, verify_identity=True):
    d1 = max((ey for tp, (ex, ey) in F1 if tp < N), default=0)
    d2 = max((ey for tp, (ex, ey) in F2 if tp < N), default=0)
    y1 = [[] for _ in range(d1 + 1)]
    y2 = [[] for _ in range(d2 + 1)]
    for tp, (ex, ey) in F1:
        if tp < N:
            while len(y1[ey]) <= ex:
                y1[ey].append(0)
            y1[ey][ex] ^= (1 << tp)
    for tp, (ex, ey) in F2:
        if tp < N:
            while len(y2[ey]) <= ex:
                y2[ey].append(0)
            y2[ey][ex] ^= (1 << tp)
    for p in y1 + y2:
        while p and p[-1] == 0:
            p.pop()
    m = d1 + d2
    mat = [[[] for _ in range(m)] for _ in range(m)]
    for r_idx in range(d2):
        for k in range(d1 + 1):
            mat[r_idx][r_idx + k] = y1[d1 - k]
    for r_idx in range(d1):
        for k in range(d2 + 1):
            mat[d2 + r_idx][r_idx + k] = y2[d2 - k]
    R = det_polyx_mat(mat, N)
    R_bivar = polyx_to_bivar(R, 0)
    if not verify_identity:
        return None, None, R_bivar
    A, B = [], []
    for r_idx in range(m):
        sub = [[mat[rr][cc] for cc in range(m - 1)] for rr in range(m) if rr != r_idx]
        cof = det_polyx_mat(sub, N)
        if not cof:
            continue
        if r_idx < d2:
            A = add_ring_polys(A, polyx_to_bivar(cof, d2 - 1 - r_idx), N)
        else:
            B = add_ring_polys(B, polyx_to_bivar(cof, d1 - 1 - (r_idx - d2)), N)
    lhs = add_ring_polys(mul_ring_polys(A, F1, 2, N), mul_ring_polys(B, F2, 2, N), N)
    assert set(lhs) == set(R_bivar), "Sylvester Bezout identity failed!"
    return A, B, R_bivar


def univ_bivar_is_unsat(R_bivar, N):
    if not R_bivar:
        return False
    terms = [(tp, (ex,)) for tp, (ex, ey) in R_bivar]
    prof, trunc = hensel_profile_ring(1, N, [terms], max_branch=2048)
    return (not trunc) and (prof[-1] == 0)


# =============================================================================
# 4. Pfaffian & F_2 Linear Algebra Helpers
# =============================================================================

def pfaffian_6x6_f2(M):
    res = 0
    for i in range(1, 6):
        if M[0][i] == 0:
            continue
        rem = [u for u in range(1, 6) if u != i]
        a = rem[0]
        for idx_b in range(1, 4):
            b = rem[idx_b]
            if M[a][b] == 0:
                continue
            rem2 = [rem[u] for u in range(1, 4) if u != idx_b]
            if M[rem2[0]][rem2[1]]:
                res ^= 1
    return res


def anf_deg(vals, k):
    a = list(vals)
    for i in range(k):
        step = 1 << i
        for m in range(1 << k):
            if m & step:
                a[m] ^= a[m ^ step]
    return max((m.bit_count() for m, v in enumerate(a) if v), default=-1)


def solve_f2_linear_random(rows_lhs, rhs, ncols, rng):
    aug = [(rows_lhs[i] | (rhs[i] << ncols)) for i in range(len(rows_lhs))]
    piv_hi = {}
    for row in aug:
        r = row
        while True:
            lhs = r & ((1 << ncols) - 1)
            if lhs == 0:
                if (r >> ncols) & 1:
                    return None
                break
            p = lhs.bit_length() - 1
            if p in piv_hi:
                r ^= piv_hi[p]
            else:
                piv_hi[p] = r
                break
    sol = [rng.randrange(2) if (j not in piv_hi) else 0 for j in range(ncols)]
    for p in sorted(piv_hi.keys()):
        r = piv_hi[p]
        val = (r >> ncols) & 1
        lower = r & ((1 << p) - 1)
        tmp = lower
        while tmp:
            lsb = tmp & -tmp
            val ^= sol[lsb.bit_length() - 1]
            tmp ^= lsb
        sol[p] = val
    return sol


# =============================================================================
# 5. Suites 0-3 (Sanity + Targets 1, 2, 3)
# =============================================================================

def suite0_sanity():
    # W1a (r=4, D=3, N=2) -> exact d_PC = 4
    r, N = 4, 2
    x, y, z, w = [var_poly(r, j) for j in range(4)]
    one = const_poly(r, 0)
    s0 = make_scyc3(x, y, z, r, N, 0)
    s1 = make_scyc3(add_ring_polys(add_ring_polys(x, y, N), one, N), add_ring_polys(y, z, N), x, r, N, 0)
    w1a = [add_ring_polys(mul_ring_polys(add_ring_polys(one, w, N), s0[i], r, N),
                          mul_ring_polys(w, s1[i], r, N), N) for i in range(3)]
    axs, _ = expand_ring_system(r, N, w1a)
    assert exact_pc_degree(8, axs, max_d=4) == 4
    print("[SUITE 0 SANITY OK] Run 12 W1a verified exact d_PC = 4.")


def suite1_target1_bivariate():
    print("\n=== SUITE 1 (TARGET 1): Bivariate (r = 2) Ceiling, Sylvester Lifting & W_BIV2_MIN ===")
    rng = random.Random(13001)

    # 1A: Exact minimal witness W_BIV2_MIN (r=2, D_ring=D_bool=2, s=2, N=2, n=4) -> d_PC = 3 > r = 2!
    F1_min = [(0, (1, 1)), (0, (1, 0)), (0, (0, 1))]
    F2_min = [(1, (1, 1)), (0, (2, 0)), (0, (0, 2)), (0, (1, 0)), (1, (1, 0)), (0, (0, 1)), (1, (0, 1)), (1, (0, 0))]
    prof, _ = hensel_profile_ring(2, 2, [F1_min, F2_min])
    axs, bd = expand_ring_system(2, 2, [F1_min, F2_min])
    d_min = exact_pc_degree(4, axs, max_d=4)
    A, B, R = sylvester_bezout_bivar(F1_min, F2_min, 2, verify_identity=True)
    prof_R, _ = hensel_profile_ring(1, 2, [[(tp, (ex,)) for tp, (ex, ey) in R]])
    assert prof == [1, 0] and d_min == 3 and bd == 2 and prof_R == [1, 0]
    assert poly_ring_deg(A) <= 2 and poly_ring_deg(B) <= 2 and poly_ring_deg(R) <= 4
    print(f"  [W_BIV2_MIN VERIFIED] r=2, D=2, N=2 (n=4): prof={prof}, d_PC={d_min} > r=2, "
          f"Sylvester A*F1+B*F2=R(x) exact (degA={poly_ring_deg(A)}, degB={poly_ring_deg(B)}, degR={poly_ring_deg(R)}, profR={prof_R})")

    # 1B: Random bivariate (D=2,3,4,5,6; s=2,3; N=2..6) + Sylvester Resultant census
    total_d2345 = 0
    max_d_d2345 = 0
    res_counts = [0, 0, 0]  # [unsat, sat_nz, zero]
    syl_ident_checked = 0
    for label, D, s, Ns, trials in [
        ("Biv-D2-s2", 2, 2, [2, 3, 4, 5, 6], 40),
        ("Biv-D2-s3", 2, 3, [2, 3, 4, 5], 30),
        ("Biv-D3-s2", 3, 2, [2, 3, 4, 5], 40),
        ("Biv-D3-s3", 3, 3, [2, 3, 4], 30),
        ("Biv-D4-s2", 4, 2, [2, 3, 4], 30),
        ("Biv-D5-s2", 5, 2, [3, 4], 40),
        ("Biv-D6-s2", 6, 2, [3, 4], 40),
    ]:
        for N in Ns:
            hist = {}
            unsat = 0
            deep = 0
            max_bd = 0
            for _ in range(trials):
                zprob = 50 if (rng.randrange(2) == 0) else 0
                sys_r = [random_ring_poly(rng, 2, D, N, zero_t0_prob=zprob) for _ in range(s)]
                prof, trunc = hensel_profile_ring(2, N, sys_r, max_branch=1024)
                if trunc or prof[-1] > 0:
                    continue
                unsat += 1
                if prof[0] > 0:
                    deep += 1
                axs, bd = expand_ring_system(2, N, sys_r)
                if bd > max_bd:
                    max_bd = bd
                d = exact_pc_degree(2 * N, axs, max_d=5 if 2 * N <= 10 else 4)
                hist[d] = hist.get(d, 0) + 1
                if D <= 5:
                    total_d2345 += 1
                    if d > max_d_d2345:
                        max_d_d2345 = d
                if s == 2 and D <= 3:
                    do_id = (syl_ident_checked < 40 and N <= 4)
                    A_c, B_c, Rx = sylvester_bezout_bivar(sys_r[0], sys_r[1], N, verify_identity=do_id)
                    if do_id:
                        assert poly_ring_deg(A_c) + poly_ring_deg(sys_r[0]) <= D * D
                        assert poly_ring_deg(B_c) + poly_ring_deg(sys_r[1]) <= D * D
                        syl_ident_checked += 1
                    if not Rx:
                        res_counts[2] += 1
                    elif univ_bivar_is_unsat(Rx, N):
                        res_counts[0] += 1
                        # Verify Theorem 1 bound d_PC <= D^2 for p=2, D>=2!
                        assert d <= D * D
                    else:
                        res_counts[1] += 1
            if unsat > 0:
                print(f"  {label} N={N} (n={2*N}): UNSAT={unsat} (deep={deep}), max_bd={max_bd}, hist={dict(sorted(hist.items()))}")

    # 1C: Adversarial Common-Factor (Res_y == 0 mod t^{N-1}) & All-4-Branch bivariate audit
    cf_tot = 0
    cf_res0 = 0
    cf_max_d = 0
    for D_g, D_h, Ns in [(1, 1, [2, 3, 4, 5]), (1, 2, [2, 3, 4, 5]), (2, 1, [2, 3, 4, 5]), (2, 2, [2, 3, 4])]:
        for N in Ns:
            for _ in range(45):
                G = random_ring_poly(rng, 2, D_g, N)
                H1 = random_ring_poly(rng, 2, D_h, N)
                H2 = random_ring_poly(rng, 2, D_h, N)
                E1 = random_ring_poly(rng, 2, D_g + D_h, 1)
                E2 = random_ring_poly(rng, 2, D_g + D_h, 1)
                F1 = add_ring_polys(mul_ring_polys(G, H1, 2, N), [(N - 1, ex) for _, ex in E1], N)
                F2 = add_ring_polys(mul_ring_polys(G, H2, 2, N), [(N - 1, ex) for _, ex in E2], N)
                prof, trunc = hensel_profile_ring(2, N, [F1, F2], max_branch=1024)
                if trunc or prof[-1] > 0 or prof[0] == 0:
                    continue
                cf_tot += 1
                axs, _ = expand_ring_system(2, N, [F1, F2])
                d = exact_pc_degree(2 * N, axs, max_d=5 if 2 * N <= 10 else 4)
                if d > cf_max_d:
                    cf_max_d = d
                if D_g + D_h <= 3:
                    _, _, Rx = sylvester_bezout_bivar(F1, F2, N, verify_identity=False)
                    if not Rx:
                        cf_res0 += 1

    print(f"  [SUMMARY TARGET 1] D<=5 random UNSAT={total_d2345}, max_d_PC={max_d_d2345}; "
          f"Sylvester Bezout verified={syl_ident_checked}; Res(U/S/0)={tuple(res_counts)}; "
          f"CommonFactor deep_UNSAT={cf_tot} (Res==0:{cf_res0}), max_d_PC={cf_max_d}")
    assert max_d_d2345 == 3 and cf_max_d == 3


def suite2_target2_fixed_rd():
    print("\n=== SUITE 2 (TARGET 2): Strictly Fixed-(r, D) Scaling Audit Across N = 2..5 ===")
    rng = random.Random(13002)

    # 2A: W2 exact trajectory (r=3, D_ring=4, D_bool=3) across N=1..5
    traj = []
    for N in [1, 2, 3, 4, 5]:
        r = 3
        x, y, z = [var_poly(r, j) for j in range(3)]
        one = const_poly(r, 0)
        x2 = mul_ring_polys(x, x, r, N)
        ox2 = add_ring_polys(one, x2, N)
        rhs = max(0, N - 2)
        s0 = make_scyc3(x, y, z, r, N, rhs)
        u1 = add_ring_polys(add_ring_polys(x, y, N), one, N)
        u2 = add_ring_polys(add_ring_polys(y, z, N), one, N)
        u3 = add_ring_polys(x, one, N)
        s1 = make_scyc3(u1, u2, u3, r, N, rhs)
        w2 = [add_ring_polys(mul_ring_polys(ox2, s0[i], r, N),
                             mul_ring_polys(x2, s1[i], r, N), N) for i in range(3)]
        prof, _ = hensel_profile_ring(r, N, w2, max_branch=2048)
        if prof[-1] == 0:
            axs, bd = expand_ring_system(r, N, w2)
            d = exact_pc_degree(r * N, axs, max_d=4)
            traj.append((N, d, prof))
        else:
            traj.append((N, "SAT", prof))
    print(f"  [W2 Trajectory r=3, D_ring=4, D_bool=3] {traj}")

    # 2B: Bit-Extractor w^2 + w = t*u (D=2) + w^2-gating (r=5, D_ring=5, D_bool=4, N=2) -> exact d_PC = 5!
    r, N = 5, 2
    x, y, z, w, u = [var_poly(r, j) for j in range(5)]
    one = const_poly(r, 0)
    w2 = mul_ring_polys(w, w, r, N)
    eq_u = add_ring_polys(mul_ring_polys(u, u, r, N), u, N)
    eq_w = add_ring_polys(add_ring_polys(w2, w, N), [(tp + 1, ex) for tp, ex in u if tp + 1 < N], N)
    twists = [
        (x, y, z),
        (add_ring_polys(add_ring_polys(x, y, N), one, N), add_ring_polys(y, z, N), x),
        (add_ring_polys(y, one, N), add_ring_polys(x, z, N), add_ring_polys(x, y, N)),
        (add_ring_polys(z, one, N), add_ring_polys(x, one, N), add_ring_polys(y, z, N)),
    ]
    S = [make_scyc3(t[0], t[1], t[2], r, N, 0) for t in twists]
    ow2, ou = add_ring_polys(one, w2, N), add_ring_polys(one, u, N)
    gates = [mul_ring_polys(ow2, ou, r, N), mul_ring_polys(ow2, u, r, N),
             mul_ring_polys(w2, ou, r, N), mul_ring_polys(w2, u, r, N)]
    eqs_be = [eq_u, eq_w] + [
        add_ring_polys(add_ring_polys(mul_ring_polys(gates[0], S[0][i], r, N),
                                      mul_ring_polys(gates[1], S[1][i], r, N), N),
                       add_ring_polys(mul_ring_polys(gates[2], S[2][i], r, N),
                                      mul_ring_polys(gates[3], S[3][i], r, N), N), N)
        for i in range(3)
    ]
    prof_be, _ = hensel_profile_ring(r, N, eqs_be)
    axs_be, bd_be = expand_ring_system(r, N, eqs_be)
    d_be = exact_pc_degree(r * N, axs_be, max_d=5)
    assert prof_be == [4, 0] and bd_be == 4 and d_be == 5
    print(f"  [BitExt-w2-4Branch VERIFIED] r=5, D_ring=5, D_bool={bd_be}, N=2 (n=10): prof={prof_be}, exact d_PC={d_be}")

    # 2C: Multi-family fixed-(r, D) scaling sweep across N = 2..5 (Rand, ConvAS, NLFSR-Trap, FrobSingJac)
    # Track total UNSAT and max d_PC per (family, r, D, N)
    for r, D, s, Ns, trials in [
        (3, 2, 3, [2, 3, 4, 5], 50),
        (3, 3, 4, [2, 3, 4], 50),
        (4, 2, 4, [2, 3, 4], 40),
        (4, 3, 4, [2, 3], 50),
    ]:
        for N in Ns:
            n = r * N
            max_c = 5 if n <= 12 else 4
            hist = {}
            unsat = 0
            for _ in range(trials):
                zprob = 60 if (rng.randrange(2) == 0) else 0
                sys_r = [random_ring_poly(rng, r, D, N, zero_t0_prob=zprob) for _ in range(s)]
                prof, trunc = hensel_profile_ring(r, N, sys_r, max_branch=512)
                if trunc or prof[-1] > 0:
                    continue
                unsat += 1
                axs, _ = expand_ring_system(r, N, sys_r)
                d = exact_pc_degree(n, axs, max_d=max_c)
                hist[d] = hist.get(d, 0) + 1
            print(f"  Rand(r={r},D={D},s={s},N={N},n={n}): UNSAT={unsat}, hist={dict(sorted(hist.items()))}")

    # ConvAS + NLFSR-Trap + FrobSingJac compact verification
    for fam in ["ConvAS", "NLFSR-Trap", "FrobSingJac"]:
        fam_tot = 0
        fam_max_d = 0
        for r, D, Ns in [(3, 2, [3, 4, 5]), (3, 3, [3, 4]), (4, 2, [3, 4]), (4, 3, [3])]:
            for N in Ns:
                n = r * N
                max_c = 5 if n <= 12 else 4
                for _ in range(45):
                    sys_r = []
                    if fam == "ConvAS":
                        for j in range(r - 1):
                            xj = var_poly(r, j)
                            lhs = add_ring_polys(mul_ring_polys(xj, xj, r, N), xj, N)
                            Q = random_ring_poly(rng, r, D, N - 1)
                            sys_r.append(add_ring_polys(lhs, [(tp + 1, ex) for tp, ex in Q], N))
                        for _e in range(2):
                            sys_r.append(random_ring_poly(rng, r, D, N, zero_t0_prob=80))
                    elif fam == "NLFSR-Trap":
                        for j in range(r - 1):
                            xj = var_poly(r, j)
                            c_t = const_poly(r, 0) if rng.randrange(2) else []
                            Q = random_ring_poly(rng, r, D, N - 1)
                            sys_r.append(add_ring_polys(add_ring_polys(xj, c_t, N), [(tp + 1, ex) for tp, ex in Q], N))
                        for _e in range(2):
                            sys_r.append(random_ring_poly(rng, r, D, N, zero_t0_prob=90))
                    else:  # FrobSingJac
                        for _i in range(r):
                            P = []
                            for j in range(r):
                                if rng.randrange(2):
                                    e = [0] * r
                                    e[j] = 2
                                    P.append((0, tuple(e)))
                            if rng.randrange(2):
                                P.append((0, (0,) * r))
                            Q = random_ring_poly(rng, r, D, N - 1)
                            sys_r.append(add_ring_polys(P, [(tp + 1, ex) for tp, ex in Q], N))
                    prof, trunc = hensel_profile_ring(r, N, sys_r, max_branch=512)
                    if trunc or prof[-1] > 0 or prof[0] == 0:
                        continue
                    fam_tot += 1
                    axs, _ = expand_ring_system(r, N, sys_r)
                    d = exact_pc_degree(n, axs, max_d=max_c)
                    if d > fam_max_d:
                        fam_max_d = d
        print(f"  [{fam} Summary (r=3..4, D=2..3, N=3..5)] deep_UNSAT={fam_tot}, max_d_PC={fam_max_d}")
        assert fam_max_d <= 3

    # 2D: Exact symbolic Boolean degree growth of pure-D=2 convolutional recurrence state x_k(w_0..w_{k-1})
    N = 6
    x_poly = [{0}] + [set() for _ in range(N - 1)]
    y_poly = [set() for _ in range(N)]
    w_poly = [{1 << k} for k in range(N)]
    def mul_bp(p, q):
        out = set()
        for a in p:
            for b in q:
                m = a | b
                if m in out: out.remove(m)
                else: out.add(m)
        return out
    for k in range(1, N):
        xk = set(y_poly[k - 1])
        yk = set(w_poly[k - 1])
        for a in range(k):
            xk.symmetric_difference_update(mul_bp(w_poly[a], x_poly[k - 1 - a]))
            yk.symmetric_difference_update(mul_bp(x_poly[a], y_poly[k - 1 - a]))
            yk.symmetric_difference_update(mul_bp(w_poly[a], y_poly[k - 1 - a]))
        x_poly[k], y_poly[k] = xk, yk
    degs_x = [max((m.bit_count() for m in p), default=0) for p in x_poly]
    degs_y = [max((m.bit_count() for m in p), default=0) for p in y_poly]
    print(f"  [Conv-State Symbolic Degree Growth N=6] deg_bool(x_0..x_5)={degs_x}, deg_bool(y_0..y_5)={degs_y}")


def suite3_target3_pfaffian7():
    print("\n=== SUITE 3 (TARGET 3): 7x7 Pfaffian Pure-Quadratic (D = 2, N = 2) Dynamic-PC Audit ===")
    rng = random.Random(13010)

    # 3A: Unitriangular 7x7 Pfaffian (rank-6 everywhere, det L = 1) -> exact d_PC = 3 collapse via x^T A x = 0!
    for k in [4, 5]:
        n_act = 7 + k
        hist = {}
        for _ in range(15):
            A = [[[0] * 7 for _ in range(7)] for _ in range(k + 1)]
            for i in range(3):
                A[0][i][3 + i] = A[0][3 + i][i] = 1
            for (ri, cj) in [(0, 4), (0, 5), (1, 5)]:
                for c in range(k + 1):
                    bit = rng.randrange(2)
                    A[c][ri][cj] = A[c][cj][ri] = bit
            for ri in range(6):
                for c in range(k + 1):
                    bit = rng.randrange(2)
                    A[c][ri][6] = A[c][6][ri] = bit
            axioms = []
            for i in range(7):
                eq = set([0]) if i == 6 else set()
                for j in range(7):
                    if A[0][i][j]: eq.symmetric_difference_update({1 << j})
                    for c in range(k):
                        if A[c + 1][i][j]: eq.symmetric_difference_update({(1 << j) | (1 << (7 + c))})
                axioms.append(eq)
            assert is_unsat_bruteforce(n_act, axioms)
            d = exact_pc_degree(n_act, axioms, max_d=4)
            hist[d] = hist.get(d, 0) + 1
        print(f"  Unitri7x7(const_b=e_7, k={k}, r={7+k}, n_act={n_act}): hist={dict(sorted(hist.items()))}")
        assert set(hist.keys()) <= {2, 3}

    # 3B: Truly Generic (no zero block) Rank-6-Everywhere 7x7 Pfaffian at k=5 (r=12, n_act=12)
    # Verify ALL 7 Pfaffians have exact ANF degree 3 AND deg<=2 left-kernel nullity == 0,
    # YET exact d_PC == 4 for BOTH affine b(w) and quadratic b(w)!
    rng_g = random.Random(13099)
    k = 5
    n_act = 12
    found = 0
    aff_hist = {}
    quad_hist = {}
    zero_nullity_cnt = 0
    w_monos_2 = [()] + [(c,) for c in range(k)] + [(c1, c2) for c1 in range(k) for c2 in range(c1 + 1, k)]
    for trial in range(4000):
        if found >= 8:
            break
        A = [[[0] * 7 for _ in range(7)] for _ in range(k + 1)]
        for p in [(0, 1), (2, 3), (4, 5)]:
            A[0][p[0]][p[1]] = A[0][p[1]][p[0]] = 1
        for c in range(1, k + 1):
            for i in range(7):
                for j in range(i + 1, 7):
                    bit = 1 if rng_g.randrange(3) == 0 else 0
                    A[c][i][j] = A[c][j][i] = bit
        ok = True
        lam_table = []
        rows_aff, rhs_aff = [], []
        for wmask in range(32):
            Mw = [[0] * 7 for _ in range(7)]
            for i in range(7):
                for j in range(i + 1, 7):
                    v = A[0][i][j]
                    for c in range(k):
                        if (wmask >> c) & 1:
                            v ^= A[c + 1][i][j]
                    Mw[i][j] = Mw[j][i] = v
            lam = [pfaffian_6x6_f2([[Mw[i][j] for j in range(7) if j != skip] for i in range(7) if i != skip])
                   for skip in range(7)]
            if not any(lam):
                ok = False
                break
            lam_table.append(lam)
            row = 0
            for i in range(7):
                if lam[i]:
                    row |= (1 << i)
                    for c in range(k):
                        if (wmask >> c) & 1:
                            row |= (1 << ((c + 1) * 7 + i))
            rows_aff.append(row)
            rhs_aff.append(1)
        if not ok:
            continue
        degs = [anf_deg([lam_table[w][i] for w in range(32)], k) for i in range(7)]
        if min(degs) < 3:
            continue
        sol_aff = solve_f2_linear_random(rows_aff, rhs_aff, 7 * (k + 1), rng_g)
        if sol_aff is None:
            continue
        # Verify deg<=2 pure-w left-kernel nullity
        piv = {}
        ncols_k = 7 * len(w_monos_2)
        for wmask in range(32):
            Mw = [[0] * 7 for _ in range(7)]
            for i in range(7):
                for j in range(i + 1, 7):
                    v = A[0][i][j]
                    for c in range(k):
                        if (wmask >> c) & 1:
                            v ^= A[c + 1][i][j]
                    Mw[i][j] = Mw[j][i] = v
            for j in range(7):
                row = 0
                for m_idx, wm in enumerate(w_monos_2):
                    if all((wmask >> c) & 1 for c in wm):
                        for i in range(7):
                            if Mw[i][j]:
                                row |= (1 << (m_idx * 7 + i))
                while row:
                    p = row.bit_length() - 1
                    if p in piv:
                        row ^= piv[p]
                    else:
                        piv[p] = row
                        break
        nullity = ncols_k - len(piv)
        if nullity == 0:
            zero_nullity_cnt += 1
        # Evaluate exact PC degree for affine b(w)
        axioms = []
        for i in range(7):
            eq = set()
            if sol_aff[i]: eq.symmetric_difference_update({0})
            for c in range(k):
                if sol_aff[(c + 1) * 7 + i]: eq.symmetric_difference_update({1 << (7 + c)})
            for j in range(7):
                if A[0][i][j]: eq.symmetric_difference_update({1 << j})
                for c in range(k):
                    if A[c + 1][i][j]: eq.symmetric_difference_update({(1 << j) | (1 << (7 + c))})
            if eq: axioms.append(eq)
        assert is_unsat_bruteforce(n_act, axioms)
        d_aff = exact_pc_degree(n_act, axioms, max_d=5)
        aff_hist[d_aff] = aff_hist.get(d_aff, 0) + 1
        # Also verify quadratic b(w) on first 3 instances (still pure D_ring=D_bool=2!)
        if found < 3:
            rows_q, rhs_q = [], []
            for wmask in range(32):
                lam = lam_table[wmask]
                row = 0
                for m_idx, wm in enumerate(w_monos_2):
                    if all((wmask >> c) & 1 for c in wm):
                        for i in range(7):
                            if lam[i]: row |= (1 << (m_idx * 7 + i))
                rows_q.append(row)
                rhs_q.append(1)
            sol_q = solve_f2_linear_random(rows_q, rhs_q, 7 * len(w_monos_2), rng_g)
            axioms_q = []
            for i in range(7):
                eq = set()
                for m_idx, wm in enumerate(w_monos_2):
                    if sol_q[m_idx * 7 + i]:
                        mm = 0
                        for c in wm: mm |= (1 << (7 + c))
                        eq.symmetric_difference_update({mm})
                for j in range(7):
                    if A[0][i][j]: eq.symmetric_difference_update({1 << j})
                    for c in range(k):
                        if A[c + 1][i][j]: eq.symmetric_difference_update({(1 << j) | (1 << (7 + c))})
                if eq: axioms_q.append(eq)
            assert is_unsat_bruteforce(n_act, axioms_q)
            d_q = exact_pc_degree(n_act, axioms_q, max_d=5)
            quad_hist[d_q] = quad_hist.get(d_q, 0) + 1
        found += 1

    print(f"  GenericRk6-7x7(k=5, r=12, n_act=12, ALL 7 Pf_ANF_deg==3): found={found}, "
          f"zero_deg<=2_kernel={zero_nullity_cnt}/{found}, aff_d_PC={dict(sorted(aff_hist.items()))}, "
          f"quad_d_PC={dict(sorted(quad_hist.items()))}")
    assert found >= 6 and zero_nullity_cnt == found and aff_hist == {4: found} and quad_hist == {4: 3}


def main():
    t0 = time.monotonic_ns()
    suite0_sanity()
    suite1_target1_bivariate()
    suite2_target2_fixed_rd()
    suite3_target3_pfaffian7()
    print(f"\nALL SUITES PASSED (ZERO FLOATS) in {(time.monotonic_ns() - t0) // 1000000} ms.")


if __name__ == "__main__":
    main()
