#!/usr/bin/env python3
"""
Swarm Run 12: Exact zero-float diagnostic of d_PC(N) for fixed-size POLY-SYS_{r,D}(F_2[t]/(t^N)).
Tests:
  1. Univariate (r=1, fixed D) branching trees vs. Tree-Splitting PC Ceiling Theorem.
  2. 1-level branch-gated S_{cyc,3} adversary (r=4, D=3 and quadraticized D=2).
  3. 2-level / recursive branch-gating and fixed-(r,D) systems across N=1..5 targeting d_PC >= 4, 5.
Pure int, zero floats, python3 -u -W error.
"""

from itertools import combinations
import random
import time

# ==============================================================================
# 1. Exact Bitmask Polynomial Arithmetic over F_2 (Reduced mod v^2 - v)
# ==============================================================================

def poly_mul(p: int, q: int, mul_table) -> int:
    """Multiply two polynomials represented as int bitmasks over F_2."""
    # Unused for large tables; we use direct monomial-bit representation below.
    raise NotImplementedError


def ring_expand_poly(terms, r: int, N: int):
    """
    Expand a polynomial F(x_0, ..., x_{r-1}) over R_N = F_2[t]/(t^N) into N bit-level
    reduced Boolean polynomials (each represented as a set/frozenset of var-bitmasks,
    or dict of monom_mask -> 1 mod 2).

    `terms` is a list of (t_pow, var_exps_tuple) where var_exps_tuple has length r
    with nonnegative integer exponents, representing t^{t_pow} * prod_j x_j^{e_j}.
    Variable index for x_{j, k} is j * N + k (0 <= j < r, 0 <= k < N).
    Returns list `layers` of length N, where layers[k] is a set of int bitmasks
    (monomials over {0..r*N-1}) present mod 2 in the t^k-coefficient.
    """
    # Represent a polynomial in R_N[v] as a list of length N of sets of monom_masks
    def add_layer(acc: set, src: set):
        acc.symmetric_difference_update(src)

    def mul_rn(A, B):
        # Multiply two R_N[v] polynomials A, B (length-N lists of sets of int bitmasks)
        res = [set() for _ in range(N)]
        for i in range(N):
            if not A[i]:
                continue
            for j in range(N - i):
                if not B[j]:
                    continue
                target = res[i + j]
                for ma in A[i]:
                    for mb in B[j]:
                        m = ma | mb  # Boolean reduction v^2 = v!
                        if m in target:
                            target.remove(m)
                        else:
                            target.add(m)
        return res

    # Precompute x_j = sum_{k=0}^{N-1} x_{j,k} t^k
    var_rn = []
    for j in range(r):
        p = [set() for _ in range(N)]
        for k in range(N):
            p[k].add(1 << (j * N + k))
        var_rn.append(p)

    # Cache powers x_j^e
    pow_cache = {}
    def var_pow(j: int, e: int):
        if e == 0:
            one = [set() for _ in range(N)]
            one[0].add(0)
            return one
        if (j, e) in pow_cache:
            return pow_cache[(j, e)]
        if e == 1:
            res = var_rn[j]
        else:
            # In char 2, (sum x_{j,k} t^k)^2 = sum x_{j,k} t^{2k}
            if e % 2 == 0:
                half = var_pow(j, e // 2)
                res = [set() for _ in range(N)]
                for k in range(N):
                    if 2 * k < N and half[k]:
                        res[2 * k] = set(half[k])
            else:
                res = mul_rn(var_pow(j, e - 1), var_rn[j])
        pow_cache[(j, e)] = res
        return res

    total = [set() for _ in range(N)]
    for t_pow, exps in terms:
        if t_pow >= N:
            continue
        cur = [set() for _ in range(N)]
        cur[t_pow].add(0)
        for j, e in enumerate(exps):
            if e > 0:
                cur = mul_rn(cur, var_pow(j, e))
        for k in range(N):
            if cur[k]:
                add_layer(total[k], cur[k])
    return total


def eval_polys_f2(polys_sets, n: int, assign_mask: int) -> bool:
    """Check if assign_mask (bit i = value of v_i) satisfies all polys over F_2."""
    for s in polys_sets:
        val = 0
        for m in s:
            if (m & assign_mask) == m:
                val ^= 1
        if val:
            return False
    return True


def is_sat_hensel(system_polys, r: int, N: int) -> bool:
    """
    Exact SAT check over R_N = F_2[t]/(t^N) using layer-by-layer Hensel lifting.
    `system_polys` is a list of length-N layer lists (output of ring_expand_poly).
    Much faster than 2^{rN} brute force when pruned by lower layers!
    """
    # Group equations by layer k: equations at layer k only depend on variables
    # x_{j,0..k} (i.e., bit positions j*N + 0..k).
    layer_eqs = [[] for _ in range(N)]
    for layers in system_polys:
        for k in range(N):
            if layers[k]:
                layer_eqs[k].append(layers[k])

    live = [0]
    for k in range(N):
        next_live = []
        eqs_k = layer_eqs[k]
        bit_shifts = [j * N + k for j in range(r)]
        for base in live:
            for choice in range(1 << r):
                mask = base
                for j in range(r):
                    if (choice >> j) & 1:
                        mask |= (1 << bit_shifts[j])
                ok = True
                for s in eqs_k:
                    val = 0
                    for m in s:
                        if (m & mask) == m:
                            val ^= 1
                    if val:
                        ok = False
                        break
                if ok:
                    next_live.append(mask)
        live = next_live
        if not live:
            return False
    return True


def hensel_profile(system_polys, r: int, N: int):
    """Return list of live branch counts at layers k = 0..N-1."""
    layer_eqs = [[] for _ in range(N)]
    for layers in system_polys:
        for k in range(N):
            if layers[k]:
                layer_eqs[k].append(layers[k])
    counts = []
    live = [0]
    for k in range(N):
        next_live = []
        eqs_k = layer_eqs[k]
        bit_shifts = [j * N + k for j in range(r)]
        for base in live:
            for choice in range(1 << r):
                mask = base
                for j in range(r):
                    if (choice >> j) & 1:
                        mask |= (1 << bit_shifts[j])
                ok = True
                for s in eqs_k:
                    val = 0
                    for m in s:
                        if (m & mask) == m:
                            val ^= 1
                    if val:
                        ok = False
                        break
                if ok:
                    next_live.append(mask)
        live = next_live
        counts.append(len(live))
        if not live:
            counts.extend([0] * (N - 1 - k))
            break
    return counts


# ==============================================================================
# 2. Exact Graded Bitmask PC Solver over F_2 (Proposition 1.1)
# ==============================================================================

_MONOM_CACHE = {}

def get_monom_indexing(n: int, d: int):
    """
    Build graded monomial ordering for n Boolean variables up to degree d.
    Lower-degree monomials get LOWER bit indices so upper-triangular pivot
    elimination keeps V_{<= d-1} cleanly separated (Prop 1.1).
    """
    key = (n, d)
    if key in _MONOM_CACHE:
        return _MONOM_CACHE[key]
    monoms = [0]  # degree 0: constant 1 at index 0
    deg_bounds = [1]  # deg_bounds[k] = number of monomials of degree <= k
    for k in range(1, d + 1):
        for comb in combinations(range(n), k):
            m = 0
            for v in comb:
                m |= (1 << v)
            monoms.append(m)
        deg_bounds.append(len(monoms))
    m_to_idx = {m: i for i, m in enumerate(monoms)}
    num_low = deg_bounds[d - 1] if d >= 1 else 0
    # Precompute multiplication table: mult[v][idx] = idx_of(monoms[idx] | (1 << v))
    # for idx < num_low (degree <= d-1).
    mult = [[0] * num_low for _ in range(n)]
    for v in range(n):
        vbit = 1 << v
        row = mult[v]
        for idx in range(num_low):
            row[idx] = m_to_idx[monoms[idx] | vbit]
    res = (monoms, m_to_idx, deg_bounds, mult)
    _MONOM_CACHE[key] = res
    return res


def pc_refutes_f2(polys_sets, n: int, d: int) -> bool:
    """
    Exact Proposition 1.1 graded closure PC test at degree d over F_2.
    Returns True iff standard Boolean PC refutes `polys_sets` at degree <= d.
    Note: ignores axioms of degree > d? Wait: in standard PC, an axiom of degree > d
    cannot even be used in a degree-d refutation! So we only include axioms of deg <= d.
    """
    monoms, m_to_idx, deg_bounds, mult = get_monom_indexing(n, d)
    num_low = deg_bounds[d - 1] if d >= 1 else 0

    pivots = {}  # msb_index -> row_bitmask
    queue = []   # low-degree basis rows (msb < num_low) waiting to be multiplied by vars

    def insert_row(row: int) -> bool:
        while row:
            msb = row.bit_length() - 1
            piv = pivots.get(msb)
            if piv is None:
                pivots[msb] = row
                if msb == 0:
                    return True  # Derived 1 = 0!
                if msb < num_low:
                    queue.append(row)
                return False
            row ^= piv
        return False

    # Load all axioms of degree <= d
    for s in polys_sets:
        if not s:
            continue
        max_deg = 0
        for m in s:
            dg = m.bit_count()
            if dg > max_deg:
                max_deg = dg
        if max_deg > d:
            continue
        row = 0
        for m in s:
            row |= (1 << m_to_idx[m])
        if insert_row(row):
            return True

    # Closure under multiplication of V_{<= d-1} by all variables
    q_idx = 0
    while q_idx < len(queue):
        base = queue[q_idx]
        q_idx += 1
        # Extract set bit indices of base
        bits = []
        tmp = base
        while tmp:
            lsb = tmp & -tmp
            bits.append(lsb.bit_length() - 1)
            tmp ^= lsb
        for v in range(n):
            mv = mult[v]
            prod = 0
            for idx in bits:
                prod ^= (1 << mv[idx])
            if insert_row(prod):
                return True
    return False


def exact_d_pc(polys_sets, n: int, max_d: int = 5):
    """Return exact minimum d_PC in {0..max_d}, or None if > max_d."""
    for d in range(max_d + 1):
        if pc_refutes_f2(polys_sets, n, d):
            return d
    return None


def flatten_system(system_polys):
    out = []
    for layers in system_polys:
        for s in layers:
            if s:
                out.append(s)
    return out


# ==============================================================================
# 3. Suite 1: Univariate (r = 1) Branching Trees vs. Tree-Splitting Ceiling
# ==============================================================================

def run_suite1():
    print("=" * 72)
    print("SUITE 1: Univariate (r=1) Branching Trees over F_2[t]/(t^N)")
    print("=" * 72)
    rng = random.Random(20261209)

    # 1A: Explicit quartic & sextic multi-branch UNSAT polynomials
    # Quartic with 2 double roots at t^0: x^4 + x^2 = (x^2+x)^2
    # Branch x_0=0: x = t*y => t^4 y^4 + t^2 y^2 + ...
    # Branch x_0=1: x = 1+t*y => t^4 y^4 + t^2 y^2 + ...
    # Add t^2*(x^3 + ...) or t^3*... to force deep UNSAT on both branches
    explicit_univar = [
        ("Quartic 2-branch N=5", 4, 5, [
            (0, (4,)), (0, (2,)),
            (2, (3,)), (2, (1,)),
            (3, (2,)), (3, (0,)),
            (4, (1,)),
        ]),
        ("Quartic 2-branch N=7", 4, 7, [
            (0, (4,)), (0, (2,)),
            (2, (2,)),  # Wait: x^4 + x^2 + t^2 x^2 + ...
            (3, (3,)), (3, (1,)),
            (4, (2,)), (5, (1,)), (6, (0,)),
        ]),
        ("Quartic deep-2-branch N=8", 4, 8, [
            (0, (4,)), (0, (2,)),
            (2, (3,)), (2, (2,)),
            (4, (2,)), (4, (1,)),
            (6, (1,)), (7, (0,)),
        ]),
        ("Sextic 2-branch N=6", 6, 6, [
            (0, (6,)), (0, (4,)), (0, (2,)),
            (1, (5,)), (1, (3,)), (1, (1,)),
            (2, (4,)), (2, (2,)),
            (4, (3,)), (4, (1,)), (5, (0,)),
        ]),
    ]

    for name, D, N, terms in explicit_univar:
        sys_p = [ring_expand_poly(terms, 1, N)]
        sat = is_sat_hensel(sys_p, 1, N)
        prof = hensel_profile(sys_p, 1, N)
        if not sat:
            d = exact_d_pc(flatten_system(sys_p), N, max_d=min(D + 2, N))
            print(f"  {name:28s}: UNSAT, prof={prof}, d_PC={d} (bound={max(D,2)+D.bit_length()-1})")
        else:
            print(f"  {name:28s}: SAT, prof={prof}")

    # 1B: Targeted search for MAX d_PC among branching univariate UNSAT polynomials
    # Force f(x) mod t to be divisible by (x^2+x)^2 (for D=4,5,6) or (x^2+x) (for D=2,3)
    for D, N, trials in [(2, 8, 200), (3, 8, 300), (4, 8, 400), (4, 10, 200), (5, 8, 200), (6, 7, 150)]:
        max_d_seen = -1
        deep_unsat = 0
        dist = {}
        best_prof = None
        for _ in range(trials):
            # Build f(x) = sum_{j=0}^D c_j(t) x^j with (x^2+x)^2 | f mod t if D>=4 else (x^2+x) | f mod t
            terms = []
            if D >= 4:
                # Start with (x^2+x)^2 * q(x) mod t so both 0 and 1 are double roots
                q_deg = D - 4
                q_bits = [rng.randint(0, 1) for _ in range(q_deg + 1)]
                if not any(q_bits):
                    q_bits[0] = 1
                # Multiply (x^4 + x^2) by q(x)
                c0 = [0] * (D + 1)
                for i, b in enumerate(q_bits):
                    if b:
                        c0[i + 4] ^= 1
                        c0[i + 2] ^= 1
                for j in range(D + 1):
                    if c0[j]:
                        terms.append((0, (j,)))
                # Higher layers t^1..t^{N-1}
                for k in range(1, N):
                    for j in range(D + 1):
                        if rng.randint(0, 2) == 0:
                            terms.append((k, (j,)))
            else:
                # (x^2+x) * q(x) mod t
                q_deg = D - 2
                q_bits = [rng.randint(0, 1) for _ in range(q_deg + 1)]
                if not any(q_bits):
                    q_bits[0] = 1
                c0 = [0] * (D + 1)
                for i, b in enumerate(q_bits):
                    if b:
                        c0[i + 2] ^= 1
                        c0[i + 1] ^= 1
                for j in range(D + 1):
                    if c0[j]:
                        terms.append((0, (j,)))
                for k in range(1, N):
                    for j in range(D + 1):
                        if rng.randint(0, 2) == 0:
                            terms.append((k, (j,)))

            sys_p = [ring_expand_poly(terms, 1, N)]
            prof = hensel_profile(sys_p, 1, N)
            if prof[-1] == 0 and prof[0] >= 2 and prof[min(2, N - 2)] >= 2:
                deep_unsat += 1
                # Also check deep UNSAT (survives at least to layer >= 2)
                d = exact_d_pc(flatten_system(sys_p), N, max_d=min(D + 2, 6))
                dist[d] = dist.get(d, 0) + 1
                if d is not None and d > max_d_seen:
                    max_d_seen = d
                    best_prof = prof
        bound = max(D, 2) + (D.bit_length() - 1)
        print(f"  Univar D={D}, N={N:2d}: deep_branch_UNSAT={deep_unsat:3d}/{trials}, "
              f"d_PC_dist={dict(sorted(dist.items()))}, max_d={max_d_seen}, bound={bound}, best_prof={best_prof}")


# ==============================================================================
# 4. Suite 2: 1-Level Branch-Gated S_{cyc,3} Adversary (Breaking d_PC = 3?!)
# ==============================================================================

def scyc3_terms_transformed(r: int, w_idx, w_val, M_rows, shift, c_pows, N: int):
    """
    Construct terms for gated S_{cyc,3}(L(x,y,z)):
    Let u_a = sum_{b=0}^2 M_rows[a][b] * x_b + shift[a] (for a = 0, 1, 2).
    Eq a: u_a * u_{(a+1)%3} + t * u_{(a+2)%3}^2 + t^{c_pows[a]} = 0.
    If w_idx is not None:
      w_val == 0 => multiply by (1 + x_{w_idx})
      w_val == 1 => multiply by x_{w_idx}
    Returns list of 3 term-lists.
    """
    # Represent linear forms u_a as list of (const_or_var)
    # Use helper to expand product of linear forms into (t_pow, exps)
    def lin_to_poly(row, s):
        # dict: exps_tuple -> coeff mod 2
        res = {}
        if s:
            res[(0,) * r] = 1
        for b in range(3):
            if row[b]:
                e = [0] * r
                e[b] = 1
                t = tuple(e)
                res[t] = res.get(t, 0) ^ 1
        return {k: v for k, v in res.items() if v}

    def mul_d(A, B):
        res = {}
        for ea, va in A.items():
            for eb, vb in B.items():
                e = tuple(ea[i] + eb[i] for i in range(r))
                res[e] = res.get(e, 0) ^ (va & vb)
        return {k: v for k, v in res.items() if v}

    def sq_d(A):
        res = {}
        for ea, va in A.items():
            e = tuple(2 * x for x in ea)
            res[e] = res.get(e, 0) ^ va
        return {k: v for k, v in res.items() if v}

    us = [lin_to_poly(M_rows[a], shift[a]) for a in range(3)]
    gate = None
    if w_idx is not None:
        e_w = [0] * r
        e_w[w_idx] = 1
        if w_val == 0:
            gate = {(0,) * r: 1, tuple(e_w): 1}
        else:
            gate = {tuple(e_w): 1}

    eqs = []
    for a in range(3):
        p0 = mul_d(us[a], us[(a + 1) % 3])
        p1 = sq_d(us[(a + 2) % 3])
        # Build (t_pow, exps) list
        t_dict = {}  # (t_pow, exps) -> coeff
        def add_poly(t_off, poly):
            if t_off >= N:
                return
            if gate is not None:
                poly = mul_d(gate, poly)
            for e, v in poly.items():
                if v:
                    k = (t_off, e)
                    t_dict[k] = t_dict.get(k, 0) ^ 1
        add_poly(0, p0)
        add_poly(1, p1)
        if c_pows[a] < N:
            add_poly(c_pows[a], {(0,) * r: 1})
        eqs.append([k for k, v in t_dict.items() if v])
    return eqs


def combine_terms(tA, tB):
    d = {}
    for k in tA:
        d[k] = d.get(k, 0) ^ 1
    for k in tB:
        d[k] = d.get(k, 0) ^ 1
    return [k for k, v in d.items() if v]


def run_suite2():
    print("\n" + "=" * 72)
    print("SUITE 2: 1-Level Branch-Gated S_{cyc,3} Adversary (r=4, D=3)")
    print("=" * 72)

    I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    # Invertible M in GL_3(F_2) with different quadratic forms
    M_list = [
        ("Shift only (cancels quad)", I3, [1, 1, 1]),
        ("Shear M1 + shift (1,0,0)", [[1, 1, 0], [0, 1, 1], [1, 0, 0]], [1, 0, 0]),
        ("Dense M2 + shift (1,1,1)", [[1, 1, 0], [0, 1, 1], [1, 1, 1]], [1, 1, 1]),
        ("Dense M3 + shift (0,1,1)", [[1, 0, 1], [1, 1, 0], [0, 1, 1]], [0, 1, 1]),
        ("Perm+Shear M4 + shift (1,1,0)", [[0, 1, 1], [1, 0, 1], [1, 1, 1]], [1, 1, 0]),
    ]

    for N, m_val in [(2, 0), (3, 0), (4, 1)]:
        c_pows = (2 * m_val, 2 * m_val, 2 * m_val)
        print(f"\n--- N={N}, n={4*N}, c=t^{2*m_val} ---")
        for label, M, shift in M_list:
            # Verify M is invertible over F_2 (for M3 note det=0! skip singular)
            det = (M[0][0]*(M[1][1]*M[2][2] ^ M[1][2]*M[2][1])
                   ^ M[0][1]*(M[1][0]*M[2][2] ^ M[1][2]*M[2][0])
                   ^ M[0][2]*(M[1][0]*M[2][1] ^ M[1][1]*M[2][0]))
            if det == 0:
                continue
            eqsA = scyc3_terms_transformed(4, 3, 0, I3, [0, 0, 0], c_pows, N)
            eqsB = scyc3_terms_transformed(4, 3, 1, M, shift, c_pows, N)
            sys_terms = [combine_terms(eqsA[i], eqsB[i]) for i in range(3)]
            sys_p = [ring_expand_poly(t, 4, N) for t in sys_terms]
            prof = hensel_profile(sys_p, 4, N)
            sat = (prof[-1] > 0)
            if sat:
                print(f"  {label:30s}: SAT! prof={prof}")
                continue
            flat = flatten_system(sys_p)
            pc3 = pc_refutes_f2(flat, 4 * N, 3)
            pc4 = True if pc3 else pc_refutes_f2(flat, 4 * N, 4)
            d_str = "<=3" if pc3 else ("4 (BREAK!!)" if pc4 else ">=5 (SUPER-BREAK!!)")
            print(f"  {label:30s}: UNSAT, prof={prof}, d_PC={d_str}")


# ==============================================================================
# 5. Suite 3: Disjoint-Variable & 2-Level Recursive Branch-Gating (d_PC = 4, 5?!)
# ==============================================================================

def run_suite3():
    print("\n" + "=" * 72)
    print("SUITE 3: Disjoint & Recursive Multi-Level Branch-Gating")
    print("=" * 72)

    # 3A: Test gating TWO COMPLETELY DIFFERENT systems on (x,y,z) by w_0 (and w_1!)
    # Wait: what if Branch w=0 has S_{cyc,3}(x,y,z) with c=(1,1,1) at N=2,
    # and Branch w=1 has S_{cyc,3}(x,y,z) with a DIFFERENT constant or DIFFERENT equations?
    # Even cleaner: test 4-var (w, x, y, z) where w gates S_A and (1+w) gates S_B,
    # AND ALSO test 2-level gating with (w_0, w_1) using w and (w + w^2)!
    # Wait: over R_N, T(w) = w + w^2 = w_1*t + (w_2+w_1)*t^2 + ...
    # If an equation is multiplied by t, then (w + w^2) * eq has leading term w_1 * t * eq_0!
    # Even better: test BOTH:
    #   (i) 1-level gated by w with N=2,3,4 on random GL_3 + shifted S_{cyc,3}
    #   (ii) 2-level gated by (w_0, w_1) using w and w^2+w on r=4, 5 at N=2, 3, 4
    #   (iii) 1-level gated quadraticized (D=2) systems!
    #   (iv) 2-branch gated on 2 variables (w1, w2) at N=2 (r=5, n=10) -> does it hit d_PC = 5?!

    # First check (iv): 2 independent gating bits w1, w2 at N=2 (4 branches, each S_{cyc,3}!)
    #Wait: r=5 (x,y,z, w1, w2), N=2 => n=10 vars! D=4 (cubic*linear? no, (1+w1)(1+w2)*quad = D=4).
    # Let's check exact d_PC for 1-level gated (r=4, D=3, N=2) first with 20 random GL_3 transforms!
    rng = random.Random(42)
    I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]

    def rand_gl3():
        while True:
            M = [[rng.randint(0, 1) for _ in range(3)] for _ in range(3)]
            det = (M[0][0]*(M[1][1]*M[2][2] ^ M[1][2]*M[2][1])
                   ^ M[0][1]*(M[1][0]*M[2][2] ^ M[1][2]*M[2][0])
                   ^ M[0][2]*(M[1][0]*M[2][1] ^ M[1][1]*M[2][0]))
            if det:
                return M

    print("\n--- 3A: Random GL_3 + shift 1-level gated S_{cyc,3} (r=4, D=3, N=2,3) ---")
    for N, m_val in [(2, 0), (3, 0)]:
        c_pows = (2 * m_val, 2 * m_val, 2 * m_val)
        c_hist = {}
        first_break = None
        for trial in range(25):
            M = rand_gl3()
            shift = [rng.randint(0, 1) for _ in range(3)]
            # Also try differing RHS powers or same RHS
            eqsA = scyc3_terms_transformed(4, 3, 0, I3, [0, 0, 0], c_pows, N)
            eqsB = scyc3_terms_transformed(4, 3, 1, M, shift, c_pows, N)
            sys_terms = [combine_terms(eqsA[i], eqsB[i]) for i in range(3)]
            sys_p = [ring_expand_poly(t, 4, N) for t in sys_terms]
            prof = hensel_profile(sys_p, 4, N)
            if prof[-1] > 0:
                c_hist["SAT"] = c_hist.get("SAT", 0) + 1
                continue
            flat = flatten_system(sys_p)
            d = exact_d_pc(flat, 4 * N, max_d=4)
            c_hist[d] = c_hist.get(d, 0) + 1
            if d == 4 and first_break is None:
                first_break = (M, shift, prof)
        print(f"  N={N} (n={4*N}): d_PC_hist={c_hist}")
        if first_break:
            print(f"    FIRST d_PC=4 WITNESS: M={first_break[0]}, shift={first_break[1]}, prof={first_break[2]}")

    print("\n--- 3B: What if Branch 0 and Branch 1 are BOTH quadratic (D=2) via aux vars or direct? ---")
    # Test random dense systems over R_N with r=4,5,6 at N=2,3 (D=2 and D=3)
    # specifically filtering for DEEP UNSAT with >= 2 branches at t^0!
    for r, s, D, N, trials in [
        (3, 3, 3, 3, 80),
        (3, 3, 3, 4, 40),
        (4, 4, 2, 2, 150),
        (4, 4, 2, 3, 80),
        (4, 4, 3, 2, 100),
        (5, 5, 2, 2, 150),
        (6, 6, 2, 2, 100),
    ]:
        # Precompute monomials of degree <= D in r vars
        monoms_r = []
        for dg in range(D + 1):
            # all exponent tuples of sum dg (Wait: over R_N, x_i^2 != x_i! Include powers!)
            def gen_exps(idx, rem, cur):
                if idx == r:
                    if rem == 0:
                        monoms_r.append(tuple(cur))
                    return
                for e in range(rem + 1):
                    cur.append(e)
                    gen_exps(idx + 1, rem - e, cur)
                    cur.pop()
            gen_exps(0, dg, [])

        hist = {}
        deep_cnt = 0
        for _ in range(trials):
            sys_p = []
            for _eq in range(s):
                terms = []
                for k in range(N):
                    for exps in monoms_r:
                        if rng.randint(0, 1):
                            terms.append((k, exps))
                sys_p.append(ring_expand_poly(terms, r, N))
            prof = hensel_profile(sys_p, r, N)
            if prof[-1] == 0 and prof[-2] > 0:  # Deep UNSAT (SAT mod t^{N-1}, UNSAT mod t^N)
                deep_cnt += 1
                flat = flatten_system(sys_p)
                d = exact_d_pc(flat, r * N, max_d=4)
                hist[d] = hist.get(d, 0) + 1
        print(f"  Rand(r={r},s={s},D={D},N={N},n={r*N:2d}): deep_UNSAT={deep_cnt:3d}/{trials}, d_PC_hist={hist}")


# ==============================================================================
# 6. Suite 4: Targeted Breakthrough Probes (r=3 break, D=2 break, N=4 break, d_PC=5!)
# ==============================================================================

def run_suite4():
    print("\n" + "=" * 72)
    print("SUITE 4: Targeted Probes (D=2 quad, N=4 idemp, r=3 break, d_PC=5!)")
    print("=" * 72)

    I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    M1 = [[1, 1, 0], [0, 1, 1], [1, 0, 0]]
    shift1 = [1, 0, 0]

    # --- 4A: Quadraticized (D=2!) version of our d_PC=4 witness ---
    # Original witness at r=4, D=3, N=2 (vars x=0, y=1, z=2, w=3):
    # Add aux vars u0 = w*x (idx 4), u1 = w*y (idx 5), u2 = w*z (idx 6) -> r=7, D=2, N=2 (n=14)!
    # Wait: even smaller! Look at the EXACT cubic terms in eqsA + eqsB and see how many aux vars we need!
    eqsA = scyc3_terms_transformed(4, 3, 0, I3, [0, 0, 0], (0, 0, 0), 2)
    eqsB = scyc3_terms_transformed(4, 3, 1, M1, shift1, (0, 0, 0), 2)
    sys_terms = [combine_terms(eqsA[i], eqsB[i]) for i in range(3)]
    print("\n--- 4A: Inspecting our r=4, D=3, N=2 d_PC=4 witness & its D=2 quadraticization ---")
    cubic_monoms = set()
    for i, eq in enumerate(sys_terms):
        for tp, exps in eq:
            if sum(exps) >= 3:
                cubic_monoms.add(exps)
    print(f"  Original r=4, D=3, N=2 cubic monomials: {sorted(cubic_monoms)}")

    # Quadraticize: replace w*x -> u0, w*y -> u1, w*z -> u2 (only those needed!)
    # Every cubic term has w (idx 3) * quad(x,y,z). Specifically replace w*x_j (smallest j in quad) with u_j!
    # Let's check which w*x_j are actually needed:
    needed_j = set()
    for exps in cubic_monoms:
        assert exps[3] == 1
        # Pick smallest j in {0,1,2} with exps[j] >= 1
        for j in range(3):
            if exps[j] >= 1:
                needed_j.add(j)
                break
    needed_j = sorted(needed_j)
    r_q = 4 + len(needed_j)
    j_to_aux = {j: 4 + idx for idx, j in enumerate(needed_j)}
    print(f"  Quadraticization needs aux vars for w*x_j with j in {needed_j} -> r={r_q}, D=2, N=2 (n={r_q*2})")

    quad_terms = []
    for eq in sys_terms:
        new_eq = []
        for tp, exps in eq:
            e = list(exps) + [0] * len(needed_j)
            if sum(exps) == 3:
                assert e[3] == 1
                for j in needed_j:
                    if e[j] >= 1:
                        e[3] -= 1
                        e[j] -= 1
                        e[j_to_aux[j]] += 1
                        break
            assert sum(e) <= 2
            new_eq.append((tp, tuple(e)))
        quad_terms.append(new_eq)
    # Add defining equations u_j + w * x_j = 0
    for j in needed_j:
        e1 = [0] * r_q
        e1[j_to_aux[j]] = 1
        e2 = [0] * r_q
        e2[3] = 1
        e2[j] = 1
        quad_terms.append([(0, tuple(e1)), (0, tuple(e2))])

    sys_q = [ring_expand_poly(t, r_q, 2) for t in quad_terms]
    prof_q = hensel_profile(sys_q, r_q, 2)
    flat_q = flatten_system(sys_q)
    pc3_q = pc_refutes_f2(flat_q, r_q * 2, 3)
    pc4_q = True if pc3_q else pc_refutes_f2(flat_q, r_q * 2, 4)
    print(f"  Quadraticized (r={r_q}, D=2, N=2, n={r_q*2}): prof={prof_q}, pc3={pc3_q}, pc4={pc4_q}")

    # --- 4B: Idempotent-constrained w^2 + w = 0 + gated S_{cyc,3} at N=2, 4 (deep UNSAT!) ---
    print("\n--- 4B: Idempotent w^2+w=0 + gated S_{cyc,3} at N=2 (c=1) and N=4 (c=t^2) ---")
    for N, m_val in [(2, 0), (4, 1)]:
        c_pows = (2 * m_val, 2 * m_val, 2 * m_val)
        eqsA = scyc3_terms_transformed(4, 3, 0, I3, [0, 0, 0], c_pows, N)
        eqsB = scyc3_terms_transformed(4, 3, 1, M1, shift1, c_pows, N)
        sys_t = [combine_terms(eqsA[i], eqsB[i]) for i in range(3)]
        # Add idempotent equation w^2 + w = 0
        sys_t.append([(0, (0, 0, 0, 2)), (0, (0, 0, 0, 1))])
        sys_p = [ring_expand_poly(t, 4, N) for t in sys_t]
        prof = hensel_profile(sys_p, 4, N)
        flat = flatten_system(sys_p)
        pc3 = pc_refutes_f2(flat, 4 * N, 3)
        pc4 = True if pc3 else pc_refutes_f2(flat, 4 * N, 4)
        print(f"  r=4, D=3, N={N} (n={4*N:2d}), c=t^{2*m_val}: prof={prof}, pc3={pc3}, pc4={pc4}")

    # --- 4C: Can r=3 (ONLY 3 ring vars!) break d_PC = 3 (exceeding max N=1 degree r=3!)? ---
    print("\n--- 4C: Testing r=3 (ONLY 3 ring vars!) for d_PC >= 4 at N=2, 3, 4 ---")
    # Construction: (1 + x^2) * P_a(x,y,z) + x^2 * Q_a(x,y,z) = 0 mod t^4
    # Wait: P_a = S_{cyc,3}(x,y,z) with c=t^2 (forces x0=y0=z0=0, then S_{cyc,3} on (x1,y1,z1,x2,y2,z2))
    # Q_a = S_{cyc,3}(M1*(x+1,y+1,z+1)) with c=t^2 (forces x0=y0=z0=1, then S_{cyc,3} on (x1,y1,z1,x2,y2,z2))
    # Also test (1+x)*P + x*Q!
    def mul_poly_terms(tA, tB, r, N):
        d = {}
        for tp1, e1 in tA:
            for tp2, e2 in tB:
                if tp1 + tp2 < N:
                    k = (tp1 + tp2, tuple(e1[i] + e2[i] for i in range(r)))
                    d[k] = d.get(k, 0) ^ 1
        return [k for k, v in d.items() if v]

    for gate_deg, N, c_p in [(1, 4, (2, 2, 2)), (2, 4, (2, 2, 2)), (1, 3, (1, 1, 1)), (2, 3, (1, 1, 1))]:
        # Build ungated P and Q on r=3
        eqsP = scyc3_terms_transformed(3, None, 0, I3, [0, 0, 0], c_p, N)
        eqsQ = scyc3_terms_transformed(3, None, 0, M1, [1, 1, 1], c_p, N)
        g0 = [(0, (0, 0, 0)), (0, (gate_deg, 0, 0))]
        g1 = [(0, (gate_deg, 0, 0))]
        sys_t = [combine_terms(mul_poly_terms(g0, eqsP[i], 3, N), mul_poly_terms(g1, eqsQ[i], 3, N)) for i in range(3)]
        sys_p = [ring_expand_poly(t, 3, N) for t in sys_t]
        prof = hensel_profile(sys_p, 3, N)
        if prof[-1] > 0:
            print(f"  r=3, gate=x^{gate_deg}, N={N}, c=t^{c_p[0]}: SAT, prof={prof}")
        else:
            flat = flatten_system(sys_p)
            pc3 = pc_refutes_f2(flat, 3 * N, 3)
            pc4 = True if pc3 else pc_refutes_f2(flat, 3 * N, 4)
            print(f"  r=3, gate=x^{gate_deg}, N={N}, c=t^{c_p[0]}: UNSAT, prof={prof}, pc3={pc3}, pc4={pc4}")

    # Also try r=3 with x^2+x=0 idempotent? No, then x is constant 0 or 1, leaving only y,z at t^1!
    # Wait: what about 2-var S_{cyc}?! No, S_{cyc} needs 3 vars. What about r=3 at N=2,3 with D=3,4 random?
    # Let's try 4D: 4-branch gating for d_PC = 5!!
    print("\n--- 4D: 4-Branch Gating Target: Breaking d_PC = 4 -> Hitting d_PC = 5! ---")
    # (i) 2 separate selector vars w1 (idx 3), w2 (idx 4) at N=2 (r=5, n=10, D=4):
    #     4 branches (w1, w2) in {0,1}^2, each an invertible GL_3-transformed S_{cyc,3} with c=(1,1,1)!
    M_four = [
        (I3, [0, 0, 0]),
        (M1, [1, 0, 0]),
        ([[0, 1, 1], [1, 0, 1], [1, 1, 1]], [0, 1, 0]),
        ([[1, 0, 1], [0, 1, 1], [1, 1, 1]], [0, 0, 1]),
    ]
    # Check all 4 determinants are 1
    for idx_m, (M, sh) in enumerate(M_four):
        det = (M[0][0]*(M[1][1]*M[2][2] ^ M[1][2]*M[2][1])
               ^ M[0][1]*(M[1][0]*M[2][2] ^ M[1][2]*M[2][0])
               ^ M[0][2]*(M[1][0]*M[2][1] ^ M[1][1]*M[2][0]))
        assert det == 1, f"M[{idx_m}] singular!"

    # Build 4-branch system on r=5 (x,y,z,w1,w2), N=2 (n=10), with idempotents w1^2+w1=0, w2^2+w2=0
    sys_4br = [[] for _ in range(3)]
    for b1 in (0, 1):
        for b2 in (0, 1):
            M, sh = M_four[2 * b1 + b2]
            eqs_b = scyc3_terms_transformed(5, None, 0, M, sh, (0, 0, 0), 2)
            g1 = [(0, (0, 0, 0, 0, 0)), (0, (0, 0, 0, 1, 0))] if b1 == 0 else [(0, (0, 0, 0, 1, 0))]
            g2 = [(0, (0, 0, 0, 0, 0)), (0, (0, 0, 0, 0, 1))] if b2 == 0 else [(0, (0, 0, 0, 0, 1))]
            g = mul_poly_terms(g1, g2, 5, 2)
            for i in range(3):
                sys_4br[i] = combine_terms(sys_4br[i], mul_poly_terms(g, eqs_b[i], 5, 2))
    # Test BOTH without and with idempotents w1^2+w1=0, w2^2+w2=0
    for use_idemp in (False, True):
        st = list(sys_4br)
        if use_idemp:
            st.append([(0, (0, 0, 0, 2, 0)), (0, (0, 0, 0, 1, 0))])
            st.append([(0, (0, 0, 0, 0, 2)), (0, (0, 0, 0, 0, 1))])
        sys_p = [ring_expand_poly(t, 5, 2) for t in st]
        prof = hensel_profile(sys_p, 5, 2)
        if prof[-1] > 0:
            print(f"  2-selector 4-branch (r=5, D=4, N=2, idemp={use_idemp}): SAT, prof={prof}")
        else:
            flat = flatten_system(sys_p)
            d = exact_d_pc(flat, 10, max_d=5)
            print(f"  2-selector 4-branch (r=5, D=4, N=2, idemp={use_idemp}): UNSAT, prof={prof}, d_PC={d}!")

    # (ii) SINGLE-SELECTOR 2-LAYER 4-BRANCH GATING using w (bit w0) AND u = w+w^2 (bit w1 at t^1)!
    # r=4 (x,y,z,w), N=3 (n=12)!
    # Equations: sum_{b0,b1} g_{b0,b1}(w) * S^{(b0,b1)}(x,y,z) = 0 mod t^3
    # Since g_{b0,b1}(w) = t * (w0==b0)*(w1==b1) + O(t^2), at t^0 all eqs vanish,
    # at t^1 we get S^{(b0,b1)}_0(x0,y0,z0)=0, at t^2 we get S^{(b0,b1)}_1 + O(w2)!
    # Wait: to kill w2 pollution at t^2, add (w+w^2)^2 + t*(w+w^2) ... or just test with N=3 first!
    # Wait: (w+w^2) = w1*t + (w2+w1)*t^2! If we require w^4 + w = 0? No, (w+w^2) mod t^3 has w2 at t^2.
    # To make w2 = 0 (keep w0, w1 free!), impose (w+w^2)^2 + t*(w+w^2) = 0?
    # Let's check: (w+w^2)^2 = w1*t^2; t*(w+w^2) = w1*t^2; their sum is 0 mod t^3!
    # What kills w2? Look: w^4 + w^2 = (w1*t^2)^2 + w1*t^2 = w1*t^2 mod t^3.
    # Just test BOTH free w and w + w^2 = t*y (or direct)!
    print("\n--- 4E: SINGLE-SELECTOR 2-LAYER 4-BRANCH (r=4, N=3, n=12) via w and w+w^2! ---")
    # Wait: g00 = (1+w)(t+w+w^2), g01 = (1+w)(w+w^2), g10 = w(t+w+w^2), g11 = w(w+w^2)
    # Note: w has w1*t at t^1, so g_{b0,b1}(w) has t^2 terms involving w1 and w2!
    # To avoid w1*t pollution inside (1+w) and w, use (1+w^2) and w^2!
    # w^2 = w0 + w1*t^2! So:
    #   (1 + w^2) * (t + w + w^2) = t*(1+w0)*(1+w1) + t^2*(1+w0)*(w2+w1) mod t^3!
    # Wait: on branch (w0, w1), S^{(b0,b1)} mod t^2 vanishes at t^1, so at t^2 the coefficient of
    # t^2 * (...) * S^{(b0,b1)}_0 is ZERO because S^{(b0,b1)}_0 = 0 on that branch!
    # CHECK: What about the OTHER 3 branches at t^2?
    # For the branch with SAME w0 and OPPOSITE w1:
    #   On (w0=0, w1=0), g01 = (1+w^2)(w+w^2) = t^2*(w2) + O(t^3)!! So w2 STILL multiplies S^{(0,1)}_0!
    #   We can kill w2 by simply adding the equation w^2 + w + t*(...) NO:
    #   What equation in R_3 has solution set EXACTLY {w0 + w1*t : w0, w1 in F_2} (i.e. w2 = 0)?
    #   Look! w = w0 + w1*t + w2*t^2 => w + w^2 = w1*t + (w2+w1)*t^2 =>
    #   (w + w^2) + t*(w + w^2) = w1*t + w2*t^2!!
    #   No, that still has w1*t. Look at t*(w + w^2) = w1*t^2!
    #   Wait: in R_3, we want a poly vanishing iff w2 = 0!
    #   Impossible with a poly in w alone? Check: f(w0+w1*t+w2*t^2) = f(w0) + f'(w0)*(w1*t+w2*t^2) + ...
    #   Wait: if f(w) = w + w^2 + t*y, NO, y is another var. What if f(w) = (w+w^2) = w1*t + (w2+w1)*t^2?
    #   If we set N=3, and multiply by (1+w^2) and w^2, let's just TEST IT first!
    w_sq = [(0, (0, 0, 0, 2))]
    one_w_sq = [(0, (0, 0, 0, 0)), (0, (0, 0, 0, 2))]
    u_tr = [(0, (0, 0, 0, 1)), (0, (0, 0, 0, 2))]  # w + w^2 = w1*t + (w2+w1)*t^2
    t_plus_u = [(1, (0, 0, 0, 0)), (0, (0, 0, 0, 1)), (0, (0, 0, 0, 2))]  # t + w + w^2
    gates_1sel = [
        mul_poly_terms(one_w_sq, t_plus_u, 4, 3),  # (0,0)
        mul_poly_terms(one_w_sq, u_tr, 4, 3),      # (0,1)
        mul_poly_terms(w_sq, t_plus_u, 4, 3),      # (1,0)
        mul_poly_terms(w_sq, u_tr, 4, 3),          # (1,1)
    ]
    sys_1sel = [[] for _ in range(3)]
    for idx_b in range(4):
        M, sh = M_four[idx_b]
        eqs_b = scyc3_terms_transformed(4, None, 0, M, sh, (0, 0, 0), 3)
        for i in range(3):
            sys_1sel[i] = combine_terms(sys_1sel[i], mul_poly_terms(gates_1sel[idx_b], eqs_b[i], 4, 3))
    sys_p = [ring_expand_poly(t, 4, 3) for t in sys_1sel]
    prof = hensel_profile(sys_p, 4, 3)
    print(f"  1-selector 2-layer 4-branch (r=4, N=3, free w): prof={prof}")
    # Also test adding t*(w^2+w) = 0? No, that sets w1=0. What about killing w2 via (w+w^2)^2 + ...?
    # Wait: if w2 is eliminated by shifting into t^2:
    # Use gates_1sel SQUARED? No, squaring doubles t-powers!
    # Look! Let g_{00} = (1+w^2) * (t^2 + (w+w^2)^2) = t^2*(1+w0)*(1+w1) mod t^4!!
    # CHECK THAT!!
    # (w + w^2)^2 = w1*t^2 + (w2+w1)*t^4 === w1*t^2 (MOD t^4)!! ZERO w2 DEPENDENCE MOD t^4!!
    # AND w^4 = w0 + w1*t^4 === w0 (MOD t^4)!! ZERO w1, w2 DEPENDENCE MOD t^4!!
    # OH MY GOD!! READ THAT AGAIN!!
    # MOD t^4:
    #   w^4 === w_0 (mod t^4)!!
    #   (w + w^2)^2 = w^2 + w^4 === w_1 * t^2 (mod t^4)!!
    # SO AT N = 4 (r = 4, n = 16 vars — wait: at t^2 and t^3, ONLY x_0,y_0,z_0, x_1,y_1,z_1, w_0, w_1 appear!!
    # That's ONLY 8 ACTIVE VARIABLES: x_0,y_0,z_0,x_1,y_1,z_1,w_0,w_1!!):
    print("\n--- 4F: EXACT ZERO-POLLUTION 1-SELECTOR 4-BRANCH (w^4 and w^2+w^4 mod t^4)!! ---")
    w4 = [(0, (0, 0, 0, 4))]
    one_w4 = [(0, (0, 0, 0, 0)), (0, (0, 0, 0, 4))]
    w2_w4 = [(0, (0, 0, 0, 2)), (0, (0, 0, 0, 4))]  # = w1 * t^2 mod t^4!!
    t2_w2_w4 = [(2, (0, 0, 0, 0)), (0, (0, 0, 0, 2)), (0, (0, 0, 0, 4))]  # = (1+w1) * t^2 mod t^4!!
    gates_exact = [
        mul_poly_terms(one_w4, t2_w2_w4, 4, 4),
        mul_poly_terms(one_w4, w2_w4, 4, 4),
        mul_poly_terms(w4, t2_w2_w4, 4, 4),
        mul_poly_terms(w4, w2_w4, 4, 4),
    ]
    sys_ex = [[] for _ in range(3)]
    for idx_b in range(4):
        M, sh = M_four[idx_b]
        eqs_b = scyc3_terms_transformed(4, None, 0, M, sh, (0, 0, 0), 4)
        for i in range(3):
            sys_ex[i] = combine_terms(sys_ex[i], mul_poly_terms(gates_exact[idx_b], eqs_b[i], 4, 4))
    sys_p = [ring_expand_poly(t, 4, 4) for t in sys_ex]
    flat = flatten_system(sys_p)
    # Extract ONLY active variables (to verify exact n_active = 8!)
    active_vars = set()
    for s in flat:
        for m in s:
            tmp = m
            while tmp:
                lsb = tmp & -tmp
                active_vars.add(lsb.bit_length() - 1)
                tmp ^= lsb
    active_list = sorted(active_vars)
    vmap = {old: new for new, old in enumerate(active_list)}
    flat_comp = []
    for s in flat:
        ns = set()
        for m in s:
            nm = 0
            tmp = m
            while tmp:
                lsb = tmp & -tmp
                nm |= (1 << vmap[lsb.bit_length() - 1])
                tmp ^= lsb
            ns.add(nm)
        flat_comp.append(ns)
    n_act = len(active_list)
    # Brute-force SAT check on active vars
    sat_cnt = 0
    for a in range(1 << n_act):
        if eval_polys_f2(flat_comp, n_act, a):
            sat_cnt += 1
    d_ex = exact_d_pc(flat_comp, n_act, max_d=6) if sat_cnt == 0 else None
    print(f"  1-selector EXACT 4-branch (r=4, N=4, ring_D={max_ring_deg(sys_ex)}, bool_D={max_bool_deg(flat)}, "
          f"n_active={n_act}, sat={sat_cnt}): d_PC = {d_ex}!!")


# ==============================================================================
# 7. Suite 5: Sharp Frontier Probes —
#    (5A) Quadraticizing 4D (d_PC=5) -> Can pure D=2 hit d_PC=4 at small r?
#    (5B) Checking Boolean vs Ring degree of 4C (r=3, d_PC=4) & testing r=3, D=3!
#    (5C) Testing cubic D=3 for d_PC=5 & testing fixed-(r,D) growth with N!
#    (5D) Univariate D=4,6 exact d_PC >= 4? Wait: why did Suite 1 peak at d_PC=3?
# ==============================================================================

def max_bool_deg(polys_sets):
    mx = 0
    for s in polys_sets:
        for m in s:
            dg = m.bit_count()
            if dg > mx:
                mx = dg
    return mx


def max_ring_deg(sys_terms):
    mx = 0
    for eq in sys_terms:
        for tp, exps in eq:
            dg = sum(exps)
            if dg > mx:
                mx = dg
    return mx


def mul_poly_terms_g(tA, tB, r, N):
    d = {}
    for tp1, e1 in tA:
        for tp2, e2 in tB:
            if tp1 + tp2 < N:
                k = (tp1 + tp2, tuple(e1[i] + e2[i] for i in range(r)))
                d[k] = d.get(k, 0) ^ 1
    return [k for k, v in d.items() if v]


def run_suite5():
    print("\n" + "=" * 72)
    print("SUITE 5: Sharp Frontier Probes (D=2 break, r=3 D=3, D=3 d_PC=5, N-growth)")
    print("=" * 72)

    I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    M1 = [[1, 1, 0], [0, 1, 1], [1, 0, 0]]
    M_four = [
        (I3, [0, 0, 0]),
        (M1, [1, 0, 0]),
        ([[0, 1, 1], [1, 0, 1], [1, 1, 1]], [0, 1, 0]),
        ([[1, 0, 1], [0, 1, 1], [1, 1, 1]], [0, 0, 1]),
    ]

    # --- 5A: Inspect exact degrees of 4C (r=3, d_PC=4) and 4F (r=4, d_PC=5) ---
    print("\n--- 5A: Exact Ring-Degree & Boolean-Degree Audit of 4B, 4C, 4D, 4F ---")
    # 4C at N=3, gate=x^2, c=t^1:
    eqsP = scyc3_terms_transformed(3, None, 0, I3, [0, 0, 0], (1, 1, 1), 3)
    eqsQ = scyc3_terms_transformed(3, None, 0, M1, [1, 1, 1], (1, 1, 1), 3)
    g0 = [(0, (0, 0, 0)), (0, (2, 0, 0))]
    g1 = [(0, (2, 0, 0))]
    sys_4c = [combine_terms(mul_poly_terms_g(g0, eqsP[i], 3, 3), mul_poly_terms_g(g1, eqsQ[i], 3, 3)) for i in range(3)]
    flat_4c = flatten_system([ring_expand_poly(t, 3, 3) for t in sys_4c])
    print(f"  4C (r=3, N=3, n=9): ring_D={max_ring_deg(sys_4c)}, bool_D={max_bool_deg(flat_4c)}, "
          f"d_PC={exact_d_pc(flat_4c, 9, max_d=4)} (NOTE: max possible at N=1 is r=3!)")

    # Test 4C at N=1, 2, 3, 4 for the EXACT SAME FIXED (r=3, D=4) polynomial family!
    # Wait: at N=1, c=t^1 vanishes mod t -> SAT! At N=2 -> SAT! At N=3 -> UNSAT with d_PC=4!
    # Even better: check c=(t^0,t^0,t^0) vs c=(t^1,t^1,t^1) vs c=(t^2,t^2,t^2)!
    for N, c_p in [(1, (0, 0, 0)), (2, (0, 0, 0)), (3, (1, 1, 1)), (4, (2, 2, 2))]:
        eqsP_ = scyc3_terms_transformed(3, None, 0, I3, [0, 0, 0], c_p, N)
        eqsQ_ = scyc3_terms_transformed(3, None, 0, M1, [1, 1, 1], c_p, N)
        st_ = [combine_terms(mul_poly_terms_g(g0, eqsP_[i], 3, N), mul_poly_terms_g(g1, eqsQ_[i], 3, N)) for i in range(3)]
        sp_ = [ring_expand_poly(t, 3, N) for t in st_]
        prof_ = hensel_profile(sp_, 3, N)
        fl_ = flatten_system(sp_)
        if prof_[-1] == 0:
            d_ = exact_d_pc(fl_, 3 * N, max_d=4)
            print(f"    4C family (r=3, D=4) at N={N}, c=t^{c_p[0]}: UNSAT, prof={prof_}, bool_D={max_bool_deg(fl_)}, d_PC={d_}")
        else:
            print(f"    4C family (r=3, D=4) at N={N}, c=t^{c_p[0]}: SAT, prof={prof_}")

    # --- 5B: Can r=3, D=3 (cubic!) hit d_PC = 4? Search targeted 2-branch r=3, D=3! ---
    print("\n--- 5B: Testing r=3, D=3 (cubic!) for d_PC = 4 via 1-bit gate (1+x)*P + x*Q at N=2,3 ---")
    rng = random.Random(1337)
    def rand_gl3():
        while True:
            M = [[rng.randint(0, 1) for _ in range(3)] for _ in range(3)]
            det = (M[0][0]*(M[1][1]*M[2][2] ^ M[1][2]*M[2][1])
                   ^ M[0][1]*(M[1][0]*M[2][2] ^ M[1][2]*M[2][0])
                   ^ M[0][2]*(M[1][0]*M[2][1] ^ M[1][1]*M[2][0]))
            if det:
                return M

    # At r=3, D=3, N=2 (n=6) and N=3 (n=9): test (1+x)*S_A + x*S_B with c=(0,0,0) and with x^2+x=0?
    # Wait: if x^2+x=0 at r=3, x=0 or x=1 -> only 2 vars (y,z) left!
    # Without x^2+x=0, test (1+x)*S_A + x*S_B for random M, shift at N=2, 3!
    for N, c_p in [(2, (0, 0, 0)), (3, (0, 0, 0)), (3, (1, 1, 1))]:
        hist = {}
        witness = None
        for _ in range(60):
            M = rand_gl3()
            sh = [rng.randint(0, 1) for _ in range(3)]
            eqsP_ = scyc3_terms_transformed(3, None, 0, I3, [0, 0, 0], c_p, N)
            eqsQ_ = scyc3_terms_transformed(3, None, 0, M, sh, c_p, N)
            g0_ = [(0, (0, 0, 0)), (0, (1, 0, 0))]
            g1_ = [(0, (1, 0, 0))]
            st_ = [combine_terms(mul_poly_terms_g(g0_, eqsP_[i], 3, N), mul_poly_terms_g(g1_, eqsQ_[i], 3, N)) for i in range(3)]
            sp_ = [ring_expand_poly(t, 3, N) for t in st_]
            prof_ = hensel_profile(sp_, 3, N)
            if prof_[-1] > 0:
                hist["SAT"] = hist.get("SAT", 0) + 1
                continue
            fl_ = flatten_system(sp_)
            d_ = exact_d_pc(fl_, 3 * N, max_d=4)
            hist[d_] = hist.get(d_, 0) + 1
            if d_ == 4 and witness is None:
                witness = (M, sh, prof_, max_ring_deg(st_), max_bool_deg(fl_))
        print(f"  r=3, D=3, N={N}, c=t^{c_p[0]}: hist={hist}")
        if witness:
            print(f"    WITNESS d_PC=4 at r=3, D=3, N={N}: M={witness[0]}, sh={witness[1]}, prof={witness[2]}, ring_D={witness[3]}, bool_D={witness[4]}")

    # --- 5C: Can PURE QUADRATIC (D=2) break d_PC = 3?! ---
    # Test (i): Quadraticizing our d_PC=5 witness (4D: r=5, D=4, N=2) via aux vars!
    # Wait: in 4D, we have w1, w2 and (x,y,z). First reduce deg 4 -> deg 3 via z12 = w1*w2 (1 aux var -> r=6, D=3, N=2)!
    # THEN reduce deg 3 -> deg 2! Let's check BOTH steps!
    print("\n--- 5C: Degree-Reduction Audit on 4D (r=5, D=4, N=2, d_PC=5) -> D=3 and D=2! ---")
    # Build 4D system on r=6 (x=0, y=1, z=2, w1=3, w2=4, u=5 where u = w1*w2)
    # The 4 gates in terms of (w1, w2, u=w1*w2) are LINEAR!
    #   g00 = 1 + w1 + w2 + u
    #   g01 = w2 + u
    #   g10 = w1 + u
    #   g11 = u
    # So sum g_b * S^{(b)}(x,y,z) has RING DEGREE D = 3!!
    g_lin = [
        [(0, (0, 0, 0, 0, 0, 0)), (0, (0, 0, 0, 1, 0, 0)), (0, (0, 0, 0, 0, 1, 0)), (0, (0, 0, 0, 0, 0, 1))],
        [(0, (0, 0, 0, 0, 1, 0)), (0, (0, 0, 0, 0, 0, 1))],
        [(0, (0, 0, 0, 1, 0, 0)), (0, (0, 0, 0, 0, 0, 1))],
        [(0, (0, 0, 0, 0, 0, 1))],
    ]
    sys_d3 = [[] for _ in range(3)]
    for idx_b in range(4):
        M, sh = M_four[idx_b]
        eqs_b = scyc3_terms_transformed(6, None, 0, M, sh, (0, 0, 0), 2)
        for i in range(3):
            sys_d3[i] = combine_terms(sys_d3[i], mul_poly_terms_g(g_lin[idx_b], eqs_b[i], 6, 2))
    # Add u + w1*w2 = 0, w1^2+w1=0, w2^2+w2=0
    sys_d3.append([(0, (0, 0, 0, 0, 0, 1)), (0, (0, 0, 0, 1, 1, 0))])
    sys_d3.append([(0, (0, 0, 0, 2, 0, 0)), (0, (0, 0, 0, 1, 0, 0))])
    sys_d3.append([(0, (0, 0, 0, 0, 2, 0)), (0, (0, 0, 0, 0, 1, 0))])
    sp_d3 = [ring_expand_poly(t, 6, 2) for t in sys_d3]
    prof_d3 = hensel_profile(sp_d3, 6, 2)
    fl_d3 = flatten_system(sp_d3)
    pc3_d3 = pc_refutes_f2(fl_d3, 12, 3)
    pc4_d3 = True if pc3_d3 else pc_refutes_f2(fl_d3, 12, 4)
    pc5_d3 = True if pc4_d3 else pc_refutes_f2(fl_d3, 12, 5)
    print(f"  4D reduced to D=3 (r=6, D=3, N=2, n=12): ring_D={max_ring_deg(sys_d3)}, "
          f"prof={prof_d3}, pc3={pc3_d3}, pc4={pc4_d3}, pc5={pc5_d3}")

    # Now also test PURE QUADRATIC (D=2) with r=7, 8 at N=2 (n=14, 16) — random deep-UNSAT!
    print("\n--- 5D: Pure Quadratic (D=2) Deep-UNSAT Probe at r=4..8, N=2 (n=8..16) ---")
    # Wait: at N=1, random MQ-SAT hits d_PC=4 at n=9!
    # What about N=2 with r=5,6,7,8 (n=10,12,14,16)? Let's test OVERDETERMINED s=r+1 and s=r!
    # Specifically, for D=2 over R_2, test s = r and s = r+2 (higher UNSAT rate!)
    for r, s, N, trials in [
        (5, 6, 2, 120),
        (6, 7, 2, 80),
        (7, 8, 2, 60),
    ]:
        monoms_r = []
        for dg in range(3):
            def gen_e(idx, rem, cur):
                if idx == r:
                    if rem == 0:
                        monoms_r.append(tuple(cur))
                    return
                for e in range(rem + 1):
                    cur.append(e)
                    gen_e(idx + 1, rem - e, cur)
                    cur.pop()
            gen_e(0, dg, [])
        hist = {}
        deep_cnt = 0
        for _ in range(trials):
            sp = []
            for _eq in range(s):
                terms = []
                for k in range(N):
                    for exps in monoms_r:
                        if rng.randint(0, 1):
                            terms.append((k, exps))
                sp.append(ring_expand_poly(terms, r, N))
            prof = hensel_profile(sp, r, N)
            if prof[-1] == 0 and prof[-2] > 0:
                deep_cnt += 1
                fl = flatten_system(sp)
                pc3 = pc_refutes_f2(fl, r * N, 3)
                d_label = "<=3" if pc3 else ">=4 (BREAK!!)"
                hist[d_label] = hist.get(d_label, 0) + 1
        print(f"  RandQuad(r={r},s={s},D=2,N={N},n={r*N:2d}): deep_UNSAT={deep_cnt:3d}/{trials}, d_PC={hist}")

    # --- 5E: Direct Pure-Quadratic (D=2) MQ-SAT Embedded Across Layers (Can D=2 EVER hit d_PC>=4 at r<9?) ---
    # Test: What if we take a 2-layer system at r=6, D=2, N=2 (n=12) where t^0 has MANY solutions
    # (say 16 solutions, e.g., only 2 quadratic eqs at t^0!) and t^1 adds 8 bilinear/quad eqs?!
    print("\n--- 5E: Underdetermined-t^0 Pure Quadratic (D=2) Probe (r=4,5,6, N=2) ---")
    for r, s0, s_tot, trials in [(4, 1, 6, 150), (5, 2, 8, 120), (6, 2, 10, 80)]:
        monoms_r = []
        for dg in range(3):
            def gen_e2(idx, rem, cur):
                if idx == r:
                    if rem == 0:
                        monoms_r.append(tuple(cur))
                    return
                for e in range(rem + 1):
                    cur.append(e)
                    gen_e2(idx + 1, rem - e, cur)
                    cur.pop()
            gen_e2(0, dg, [])
        hist = {}
        deep_cnt = 0
        for _ in range(trials):
            sp = []
            for eq_idx in range(s_tot):
                terms = []
                # First s0 eqs have t^0 + t^1; remaining eqs start at t^1 (i.e. t * Q(x)!)
                # Wait: t * Q(x) mod t^2 ONLY depends on x_0! That's just adding more t^0 eqs at t^1!
                # To use x_1, eqs MUST have t^0 terms! So keep ALL s_tot eqs with t^0 terms,
                # OR make t^0 terms vanish on a subspace (e.g., pair up)!
                # Better: take random eqs with t^0 + t^1, where t^0 is sparse (density 1/4) so many t^0 sols survive!
                for k in range(2):
                    for exps in monoms_r:
                        if (k == 0 and rng.randint(0, 3) == 0) or (k == 1 and rng.randint(0, 1) == 0):
                            terms.append((k, exps))
                sp.append(ring_expand_poly(terms, r, 2))
            prof = hensel_profile(sp, r, 2)
            if prof[-1] == 0 and prof[0] >= 4:
                deep_cnt += 1
                fl = flatten_system(sp)
                pc3 = pc_refutes_f2(fl, r * 2, 3)
                d_label = "<=3" if pc3 else ">=4 (BREAK!!)"
                hist[d_label] = hist.get(d_label, 0) + 1
        print(f"  Sparse-t0 Quad(r={r},s={s_tot},D=2,N=2,n={r*2:2d}, >=4 t0-sols): UNSAT={deep_cnt:3d}/{trials}, d_PC={hist}")


# ==============================================================================
# 8. Suite 6: Pure Quadratic (D=2) Breakthrough Hunt (Jacobian-Syzygy & r=8,9)
#    + Univariate D=7 (popcount=3) Verification
# ==============================================================================

def run_suite6():
    print("\n" + "=" * 72)
    print("SUITE 6: Pure Quadratic (D=2) Break Hunt + Univariate D=7 Audit")
    print("=" * 72)
    rng = random.Random(20260012)

    # --- 6A: Univariate D=7 (first D with popcount(j)=3, i.e., Boolean deg 3!) ---
    # Check Boolean degree of univariate D=4,6,7 and max d_PC!
    for D, N, trials in [(4, 8, 50), (6, 8, 50), (7, 8, 250)]:
        max_bdeg = 0
        max_d = -1
        deep_cnt = 0
        dist = {}
        for _ in range(trials):
            # Force (x^2+x)^2 | f mod t so both 0 and 1 are double roots
            q_deg = D - 4
            q_bits = [rng.randint(0, 1) for _ in range(q_deg + 1)]
            q_bits[-1] = 1  # ensure exact degree D
            c0 = [0] * (D + 1)
            for i, b in enumerate(q_bits):
                if b:
                    c0[i + 4] ^= 1
                    c0[i + 2] ^= 1
            terms = [(0, (j,)) for j in range(D + 1) if c0[j]]
            for k in range(1, N):
                for j in range(D + 1):
                    if rng.randint(0, 2) == 0:
                        terms.append((k, (j,)))
            sp = [ring_expand_poly(terms, 1, N)]
            fl = flatten_system(sp)
            bd = max_bool_deg(fl)
            if bd > max_bdeg:
                max_bdeg = bd
            prof = hensel_profile(sp, 1, N)
            if prof[-1] == 0 and prof[0] >= 2 and prof[2] >= 2:
                deep_cnt += 1
                d = exact_d_pc(fl, N, max_d=5)
                dist[d] = dist.get(d, 0) + 1
                if d is not None and d > max_d:
                    max_d = d
        w2 = (D + 1).bit_length() - 1
        sharp_bound = max(w2, 2) + (D.bit_length() - 1)
        print(f"  Univar D={D}, N={N}: max_bool_D={max_bdeg} (w_2(D)={w2}), deep_UNSAT={deep_cnt:3d}/{trials}, "
              f"d_PC_dist={dict(sorted(dist.items()))}, sharp_bound={sharp_bound}")

    # --- 6B: Pure Quadratic (D=2) at r=8, N=2 (n=16) vs N=1 (n=8,9)! ---
    # Check baseline MQ-SAT at N=1 (n=8, 9) and local-ring D=2 at r=8, N=2 (n=16)!
    print("\n--- 6B: Pure Quadratic (D=2) Local-Ring r=8, N=2 (n=16) ---")
    r = 8
    monoms_q8 = []
    for dg in range(3):
        def gen8(idx, rem, cur):
            if idx == r:
                if rem == 0:
                    monoms_q8.append(tuple(cur))
                return
            for e in range(rem + 1):
                cur.append(e)
                gen8(idx + 1, rem - e, cur)
                cur.pop()
        gen8(0, dg, [])

    hist8 = {}
    deep8 = 0
    for _ in range(40):
        sp = []
        for _eq in range(9):
            terms = []
            for k in range(2):
                for exps in monoms_q8:
                    if rng.randint(0, 1):
                        terms.append((k, exps))
            sp.append(ring_expand_poly(terms, 8, 2))
        prof = hensel_profile(sp, 8, 2)
        if prof[-1] == 0 and prof[0] > 0:
            deep8 += 1
            fl = flatten_system(sp)
            pc3 = pc_refutes_f2(fl, 16, 3)
            lbl = "<=3" if pc3 else ">=4 (D=2 BREAK!!)"
            hist8[lbl] = hist8.get(lbl, 0) + 1
    print(f"  RandQuad(r=8,s=9,D=2,N=2,n=16): deep_UNSAT={deep8}/40, d_PC={hist8}")

    # --- 6C: Targeted Jacobian-Syzygy Pure Quadratic (D=2) Adversary! ---
    # Idea: Build a PURE QUADRATIC system over R_2 with r=5,6,7 where F_0(x_0) = 0 has
    # MANY t^0 solutions (e.g., an affine subspace or large variety!) AND at EVERY t^0 solution a,
    # the Jacobian J_0(a) is rank-deficient with a DIFFERENT left kernel vector lambda(a)
    # whose coordinate interpolation requires degree >= 2 in x_0!
    #
    # Concrete construction for r=6, s=6 (or r=5, s=5) over R_2 = F_2[t]/(t^2):
    # Take 2 branch variables (u, v) and 3-4 inner variables (x, y, z, ...), OR
    # take a homogeneous quadratic system F_0 = [q_1, ..., q_s] in r vars that vanishes on a
    # LARGE set S subset F_2^r (e.g. ALL vectors with u=v=0 or u=1, etc.), AND
    # choose t^1 part F_1(x_0) so that on every a in S, F_1(a) is NOT in Im(J_0(a))!
    #
    # Wait: For a quadratic F_0(x) = sum_{i<j} a_{ij} x_i x_j + sum_i b_i x_i + c,
    # the Jacobian row is linear in x: dF_0/dx_k = sum_{j!=k} a_{kj} x_j + b_k.
    # Let's specifically test:
    #   Take r=6 vars (x0, x1, x2, x3, x4, x5) with s=6 quadratic eqs where F_0 has NO
    #   constant/linear terms (so 0 is always a sol) OR random homogeneous quadratics F_0,
    #   AND specifically pick random F_1(x_0) until UNSAT mod t^2 with >= 4 sols at t^0!
    print("\n--- 6C: Homogeneous-t^0 Pure Quadratic (D=2, N=2) with Many t^0-Sols ---")
    for r_h, s_h, trials in [(5, 5, 150), (6, 6, 150), (7, 7, 100)]:
        # Homogeneous degree-2 monomials for t^0 (plus x_i^2? Over F_2, x_i^2 = x_i at t^0,
        # so pure bilinear x_i*x_j for i<j guarantees 0 AND all weight-1 vectors are t^0-solutions!!)
        # OH!! CHECK THAT!!
        # If F_0 uses ONLY cross-terms x_i * x_j (i < j), then EVERY unit vector e_0, ..., e_{r-1}
        # AND 0 is a t^0-solution (>= r+1 affinely spanning t^0-solutions!!)!
        # Let's test THIS!!
        bilin_monoms = []
        for i in range(r_h):
            for j in range(i + 1, r_h):
                e = [0] * r_h
                e[i] = 1
                e[j] = 1
                bilin_monoms.append(tuple(e))
        all_q_monoms = [(0,) * r_h]
        for i in range(r_h):
            e = [0] * r_h
            e[i] = 1
            all_q_monoms.append(tuple(e))
            e2 = [0] * r_h
            e2[i] = 2
            all_q_monoms.append(tuple(e2))
        all_q_monoms.extend(bilin_monoms)

        hist_h = {}
        deep_h = 0
        first_w = None
        for _ in range(trials):
            sp = []
            raw_sys = []
            for _eq in range(s_h):
                terms = []
                # t^0: pure bilinear x_i * x_j (so >= r_h + 1 t^0-solutions, all e_k and 0!)
                for exps in bilin_monoms:
                    if rng.randint(0, 1):
                        terms.append((0, exps))
                # t^1: arbitrary quadratic
                for exps in all_q_monoms:
                    if rng.randint(0, 1):
                        terms.append((1, exps))
                raw_sys.append(terms)
                sp.append(ring_expand_poly(terms, r_h, 2))
            prof = hensel_profile(sp, r_h, 2)
            if prof[-1] == 0 and prof[0] >= r_h + 1:
                deep_h += 1
                fl = flatten_system(sp)
                pc3 = pc_refutes_f2(fl, r_h * 2, 3)
                if not pc3:
                    pc4 = pc_refutes_f2(fl, r_h * 2, 4) if r_h <= 6 else None
                    lbl = f"4 (D=2 BREAK!!)" if pc4 else ">=4 (D=2 BREAK!!)"
                    if first_w is None:
                        first_w = (prof, len(fl))
                else:
                    lbl = "<=3"
                hist_h[lbl] = hist_h.get(lbl, 0) + 1
        print(f"  Bilin-t0 Quad(r={r_h},s={s_h},D=2,N=2,n={r_h*2:2d}): UNSAT={deep_h:3d}/{trials}, d_PC={hist_h}")
        if first_w:
            print(f"    FIRST D=2 BREAK WITNESS: prof={first_w[0]}, eqs={first_w[1]}")

    # --- 6D: Test Cubic (D=3) for d_PC = 5 at r=5,6, N=2! ---
    # Earlier 5C had r=6, D=3, N=2 -> d_PC=4. What about random dense D=3 at r=5, s=5, N=2 (n=10)?
    print("\n--- 6D: Random Cubic (D=3) at r=5, s=5, N=2 (n=10) ---")
    r5 = 5
    monoms_c5 = []
    for dg in range(4):
        def gen5(idx, rem, cur):
            if idx == r5:
                if rem == 0:
                    monoms_c5.append(tuple(cur))
                return
            for e in range(rem + 1):
                cur.append(e)
                gen5(idx + 1, rem - e, cur)
                cur.pop()
        gen5(0, dg, [])
    hist_c5 = {}
    deep_c5 = 0
    for _ in range(80):
        sp = []
        for _eq in range(5):
            terms = []
            for k in range(2):
                for exps in monoms_c5:
                    if rng.randint(0, 1):
                        terms.append((k, exps))
            sp.append(ring_expand_poly(terms, 5, 2))
        prof = hensel_profile(sp, 5, 2)
        if prof[-1] == 0 and prof[0] > 0:
            deep_c5 += 1
            fl = flatten_system(sp)
            d = exact_d_pc(fl, 10, max_d=5)
            hist_c5[d] = hist_c5.get(d, 0) + 1
    print(f"  RandCubic(r=5,s=5,D=3,N=2,n=10): deep_UNSAT={deep_c5}/80, d_PC_hist={hist_c5}")


# ==============================================================================
# 9. Suite 7: Pure Quadratic (D=2) Linear-Matrix Kernel Adversary (r=5,6,7, N=2)
#    AND Deep-Layer Fixed-(r,D) Scaling Check (N = 2, 3, 4, 5)
# ==============================================================================

def run_suite7():
    print("\n" + "=" * 72)
    print("SUITE 7: Pure Quadratic (D=2) Kernel-Interpolation Adversary (N=2)")
    print("=" * 72)
    rng = random.Random(20260777)

    # Construction: vars = (x_0..x_{m-1}, w_0..w_{k-1}), total r = m + k, N = 2, D = 2!
    # Equations:
    #   (1) x_j^2 = 0 (j=0..m-1)  ==> forces x_{j,0} = 0 mod t^2, x_{j,1} FREE!
    #   (2) sum_{j=0}^{m-1} L_{i,j}(w) * x_j + t * Q_i(w) = 0  (i=0..s-1)
    #       where L_{i,j}(w) is affine-linear in w_0..w_{k-1} (so L_{i,j}(w)*x_j is PURE D=2!)
    #       and Q_i(w) is quadratic in w (so t*Q_i(w) is PURE D=2!)
    # At t^1 (after x_{j,0}=0), this is A(w_0) * x_1 = b(w_0), an UNSAT linear system
    # for EVERY w_0 in {0,1}^k whose left kernel lambda(w_0) needs degree k to interpolate!
    for m, s_eq, k, trials in [
        (3, 3, 2, 300),  # r=5, D=2, N=2 (n=10, active=5: x1(3)+w0(2))
        (4, 4, 2, 300),  # r=6, D=2, N=2 (n=12, active=6)
        (3, 3, 3, 300),  # r=6, D=2, N=2 (n=12, active=6: x1(3)+w0(3))
        (4, 4, 3, 300),  # r=7, D=2, N=2 (n=14, active=7: x1(4)+w0(3))
        (5, 5, 3, 200),  # r=8, D=2, N=2 (n=16, active=8: x1(5)+w0(3))
        (4, 4, 4, 200),  # r=8, D=2, N=2 (n=16, active=8: x1(4)+w0(4))
    ]:
        r = m + k
        hist = {}
        unsat_cnt = 0
        best_witness = None
        for _ in range(trials):
            # Sample random affine-linear matrix A(w) of size s_eq x m over F_2[w_0..w_{k-1}]
            # A[i][j] = (const, c_0, ..., c_{k-1})
            A = [[[rng.randint(0, 1) for _ in range(k + 1)] for _ in range(m)] for _ in range(s_eq)]
            # Check if A(w0) is rank-deficient for ALL w0 in {0,1}^k!
            # Even better: construct b(w0) (quadratic in w0!) so that for each w0, b(w0) not in Im(A(w0))?
            # First filter: require rank(A(w0)) < s_eq for EVERY w0 in {0,1}^k!
            all_sing = True
            kernels = []
            for w_mask in range(1 << k):
                # Build s_eq x m binary matrix
                rows = []
                for i in range(s_eq):
                    row_bits = 0
                    for j in range(m):
                        val = A[i][j][0]
                        for b in range(k):
                            if (w_mask >> b) & 1:
                                val ^= A[i][j][1 + b]
                        if val:
                            row_bits |= (1 << j)
                    rows.append(row_bits)
                # Find a nonzero left kernel vector of rows (s_eq x m)
                # Augment row i with (1 << (m + i)) and eliminate columns 0..m-1
                pivs = {}
                ker_vec = None
                for i in range(s_eq):
                    cur = rows[i]
                    comb = 1 << i
                    while cur:
                        lsb = cur & -cur
                        p = lsb.bit_length() - 1
                        if p in pivs:
                            cur ^= pivs[p][0]
                            comb ^= pivs[p][1]
                        else:
                            pivs[p] = (cur, comb)
                            break
                    if cur == 0:
                        ker_vec = comb
                        break
                if ker_vec is None:
                    all_sing = False
                    break
                kernels.append(ker_vec)
            if not all_sing:
                continue

            # Try up to 10 random quadratic RHS Q_i(w) (deg <= 2 in w) to kill all 2^k branches
            found_rhs = None
            # Monomials of deg <= 2 in w_0..w_{k-1}
            w_monoms = [0] + [1 << b for b in range(k)]
            for b1 in range(k):
                for b2 in range(b1 + 1, k):
                    w_monoms.append((1 << b1) | (1 << b2))
            for _rhs_try in range(15):
                Q_coeffs = [[rng.randint(0, 1) for _ in range(len(w_monoms))] for _ in range(s_eq)]
                # Check if for EVERY w_mask, ker_vec . Q(w_mask) == 1 (sufficient for UNSAT!)
                ok_unsat = True
                for w_mask in range(1 << k):
                    dot = 0
                    kv = kernels[w_mask]
                    for i in range(s_eq):
                        if (kv >> i) & 1:
                            qval = 0
                            for idx_m, wm in enumerate(w_monoms):
                                if Q_coeffs[i][idx_m] and (wm & w_mask) == wm:
                                    qval ^= 1
                            dot ^= qval
                    if dot == 0:
                        ok_unsat = False
                        break
                if ok_unsat:
                    found_rhs = Q_coeffs
                    break
            if found_rhs is None:
                continue

            # Build exact R_2 polynomial system (PURE D=2!)
            sys_t = []
            for j in range(m):
                e = [0] * r
                e[j] = 2
                sys_t.append([(0, tuple(e))])
            for i in range(s_eq):
                eq = []
                for j in range(m):
                    if A[i][j][0]:
                        e = [0] * r
                        e[j] = 1
                        eq.append((0, tuple(e)))
                    for b in range(k):
                        if A[i][j][1 + b]:
                            e = [0] * r
                            e[j] = 1
                            e[m + b] = 1
                            eq.append((0, tuple(e)))
                for idx_m, wm in enumerate(w_monoms):
                    if found_rhs[i][idx_m]:
                        e = [0] * r
                        for b in range(k):
                            if (wm >> b) & 1:
                                e[m + b] = 1
                        eq.append((1, tuple(e)))
                sys_t.append(eq)

            assert max_ring_deg(sys_t) <= 2
            sp = [ring_expand_poly(t, r, 2) for t in sys_t]
            fl = flatten_system(sp)
            # Compress to active variables (x_{j,0}, x_{j,1}, w_{b,0}) for fast exact PC!
            # Wait: verify SAT=0 on FULL system too! Note x_{j,0}=0 are unit axioms, so active vars = 2m + k.
            # Actually, check exact PC on FULL r*2 variables for r<=7, or active vars (equivalent since
            # unused vars can be set to 0 in any PC proof without increasing degree!).
            act = sorted({lsb.bit_length() - 1 for s in fl for mm in s for lsb in [1] if False})
            act_set = set()
            for s in fl:
                for mm in s:
                    tmp = mm
                    while tmp:
                        lsb = tmp & -tmp
                        act_set.add(lsb.bit_length() - 1)
                        tmp ^= lsb
            act = sorted(act_set)
            vmap = {old: nw for nw, old in enumerate(act)}
            fl_c = []
            for s in fl:
                ns = set()
                for mm in s:
                    nm = 0
                    tmp = mm
                    while tmp:
                        lsb = tmp & -tmp
                        nm |= (1 << vmap[lsb.bit_length() - 1])
                        tmp ^= lsb
                    ns.add(nm)
                fl_c.append(ns)
            n_act = len(act)
            unsat_cnt += 1
            d = exact_d_pc(fl_c, n_act, max_d=5)
            hist[d] = hist.get(d, 0) + 1
            if d is not None and d >= 4 and best_witness is None:
                # Double-check on FULL r*2 variables if r <= 7!
                full_pc3 = pc_refutes_f2(fl, r * 2, 3)
                best_witness = (d, n_act, full_pc3, max_ring_deg(sys_t), max_bool_deg(fl), A, found_rhs)
        print(f"  QuadKer(m={m},k={k},r={r},D=2,N=2,n={r*2:2d}): found_UNSAT={unsat_cnt:3d}/{trials}, d_PC_hist={hist}")
        if best_witness:
            print(f"    *** PURE D=2 BREAK WITNESS!! d_PC={best_witness[0]}, n_act={best_witness[1]}, "
                  f"full_pc3={best_witness[2]}, ring_D={best_witness[3]}, bool_D={best_witness[4]} ***")


    # --- 7B: 5x5 Skew-Symmetric Pfaffian Pure-Quadratic (D=2) Adversary! ---
    # Every 5x5 skew-symmetric matrix A(w) over F_2 (symmetric, 0 diagonal) is
    # IDENTICALLY singular, with minimal left kernel = 4x4 Pfaffians (degree 2)!
    print("\n--- 7B: 5x5 Skew-Symmetric Pfaffian Pure-Quadratic (D=2, N=2) Adversary ---")
    for k, trials in [(2, 200), (3, 300), (4, 300)]:
        m = 5
        r = m + k
        hist = {}
        unsat_cnt = 0
        first_break = None
        w_monoms = [0] + [1 << b for b in range(k)]
        for b1 in range(k):
            for b2 in range(b1 + 1, k):
                w_monoms.append((1 << b1) | (1 << b2))

        for _ in range(trials):
            # Sample random 5x5 skew-symmetric (zero diagonal, symmetric) linear matrix A(w)
            A = [[[0] * (k + 1) for _ in range(m)] for _ in range(m)]
            for i in range(m):
                for j in range(i + 1, m):
                    lin = [rng.randint(0, 1) for _ in range(k + 1)]
                    A[i][j] = lin
                    A[j][i] = lin

            # Compute exact left kernel basis (wait: compute Pfaffian vector at each w_mask!)
            # For 5x5 skew-symmetric, Pf_i = Pf(A without row/col i)
            def pf4(mat, idxs):
                a, b, c, d = idxs
                return (mat[a][b] & mat[c][d]) ^ (mat[a][c] & mat[b][d]) ^ (mat[a][d] & mat[b][c])

            pfs = []
            all_rank4 = True
            for w_mask in range(1 << k):
                mat = [[0] * m for _ in range(m)]
                for i in range(m):
                    for j in range(i + 1, m):
                        val = A[i][j][0]
                        for b in range(k):
                            if (w_mask >> b) & 1:
                                val ^= A[i][j][1 + b]
                        mat[i][j] = val
                        mat[j][i] = val
                pf_vec = 0
                for i in range(m):
                    rem = [j for j in range(m) if j != i]
                    if pf4(mat, rem):
                        pf_vec |= (1 << i)
                if pf_vec == 0:
                    all_rank4 = False
                    break
                pfs.append(pf_vec)
            if not all_rank4:
                continue

            # Find quadratic RHS Q_i(w) such that pf_vec(w) . Q(w) == 1 for ALL w in {0,1}^k!
            # We can SOLVE this exact linear system over F_2 for Q_coeffs!!
            # Wait: 2^k linear constraints on m * len(w_monoms) unknowns!
            n_unk = m * len(w_monoms)
            # Gaussian elimination over F_2 with bitmasks
            eq_rows = []
            for w_mask in range(1 << k):
                row_b = 0
                pv = pfs[w_mask]
                for i in range(m):
                    if (pv >> i) & 1:
                        for idx_m, wm in enumerate(w_monoms):
                            if (wm & w_mask) == wm:
                                row_b |= (1 << (i * len(w_monoms) + idx_m))
                # RHS is 1 at bit n_unk
                eq_rows.append(row_b | (1 << n_unk))
            # Solve!
            pivs = {}
            inconsistent = False
            for row in eq_rows:
                cur = row
                while cur & ((1 << n_unk) - 1):
                    lsb = cur & -cur
                    p = lsb.bit_length() - 1
                    if p in pivs:
                        cur ^= pivs[p]
                    else:
                        pivs[p] = cur
                        break
                else:
                    if (cur >> n_unk) & 1:
                        inconsistent = True
                        break
            if inconsistent:
                continue
            # Back-substitute with random free variables
            sol = [rng.randint(0, 1) for _ in range(n_unk)]
            for p in sorted(pivs.keys(), reverse=True):
                row = pivs[p]
                rhs = (row >> n_unk) & 1
                # Compute dot with higher bits
                val = rhs
                tmp = (row & ((1 << n_unk) - 1)) ^ (1 << p)
                while tmp:
                    lsb = tmp & -tmp
                    col = lsb.bit_length() - 1
                    val ^= sol[col]
                    tmp ^= lsb
                sol[p] = val

            # Build pure D=2 R_2 system
            sys_t = []
            for j in range(m):
                e = [0] * r
                e[j] = 2
                sys_t.append([(0, tuple(e))])
            for i in range(m):
                eq = []
                for j in range(m):
                    if A[i][j][0]:
                        e = [0] * r
                        e[j] = 1
                        eq.append((0, tuple(e)))
                    for b in range(k):
                        if A[i][j][1 + b]:
                            e = [0] * r
                            e[j] = 1
                            e[m + b] = 1
                            eq.append((0, tuple(e)))
                for idx_m, wm in enumerate(w_monoms):
                    if sol[i * len(w_monoms) + idx_m]:
                        e = [0] * r
                        for b in range(k):
                            if (wm >> b) & 1:
                                e[m + b] = 1
                        eq.append((1, tuple(e)))
                sys_t.append(eq)

            assert max_ring_deg(sys_t) <= 2
            sp = [ring_expand_poly(t, r, 2) for t in sys_t]
            fl = flatten_system(sp)
            # Compress active vars (x_{j,0}, x_{j,1}, w_{b,0}) -> n_act = 2*5 + k = 10+k
            # Wait: since x_{j,0} = 0 are literal degree-1 axioms, substitute x_{j,0}=0 first?
            # NO! Test exact PC WITHOUT substituting so we don't cheat!
            # n_act = 10 + k (12, 13, 14): pc3 is instant (<15 ms), pc4 at n_act<=13 is ~0.3s!
            act_set = set()
            for s in fl:
                for mm in s:
                    tmp = mm
                    while tmp:
                        lsb = tmp & -tmp
                        act_set.add(lsb.bit_length() - 1)
                        tmp ^= lsb
            act = sorted(act_set)
            vmap = {old: nw for nw, old in enumerate(act)}
            fl_c = []
            for s in fl:
                ns = set()
                for mm in s:
                    nm = 0
                    tmp = mm
                    while tmp:
                        lsb = tmp & -tmp
                        nm |= (1 << vmap[lsb.bit_length() - 1])
                        tmp ^= lsb
                    ns.add(nm)
                fl_c.append(ns)
            n_act = len(act)
            unsat_cnt += 1
            pc3 = pc_refutes_f2(fl_c, n_act, 3)
            if pc3:
                hist["<=3"] = hist.get("<=3", 0) + 1
            else:
                pc4 = pc_refutes_f2(fl_c, n_act, 4)
                lbl = "4 (PURE D=2 BREAK!!)" if pc4 else ">=5 (PURE D=2 SUPER-BREAK!!)"
                hist[lbl] = hist.get(lbl, 0) + 1
                if first_break is None:
                    prof_w = hensel_profile(sp, r, 2)
                    assert prof_w == [1 << k, 0], f"Unexpected profile {prof_w}"
                    first_break = (lbl, n_act, max_ring_deg(sys_t), max_bool_deg(fl), prof_w)
        print(f"  Pfaffian5x5(k={k}, r={r}, D=2, N=2, n={r*2:2d}): UNSAT={unsat_cnt:3d}/{trials}, d_PC={hist}")
        if first_break:
            print(f"    *** PURE D=2 PFAFFIAN BREAK!! {first_break[0]}, n_act={first_break[1]}, "
                  f"ring_D={first_break[2]}, bool_D={first_break[3]}, prof={first_break[4]} ***")


if __name__ == "__main__":
    t0_ns = time.monotonic_ns()
    run_suite1()
    run_suite2()
    run_suite3()
    run_suite4()
    run_suite5()
    run_suite6()
    run_suite7()
    dt_ms = (time.monotonic_ns() - t0_ns) // 1_000_000
    print(f"\nTotal runtime: {dt_ms} ms")
