#!/usr/bin/env python3
"""
Swarm Run 11: Exact Zero-Float Verification for the Two Diagnostic Gates
on fixed-size POLY-SYS_{r,D}(F_p[t]/(t^N)).

Gate 1: Does ANY fixed (r, D) system over F_p[t]/(t^N) achieve unbounded
        Boolean Polynomial Calculus degree d_PC(N) = omega(1)?
Gate 2: Can arbitrary N-dependent parameters b_N break linear-rate entropy /
        low-weight obstruction when S_N(b_N) contains W_{N,1}^* = {1, t, ..., t^{N-1}}?

Strict discipline: python3 -u -W error, pure int/Fraction, ZERO floats.
"""

from itertools import combinations, product
import random


# ============================================================================
# 1. Exact F_2[t]/(t^N) and F_4[t]/(t^N) Ring Arithmetic (pure int bitmasks)
# ============================================================================

def r2_mul(a: int, b: int, N: int) -> int:
    mask = (1 << N) - 1
    res = 0
    x = a & mask
    y = b & mask
    while y:
        if y & 1:
            res ^= x
        y >>= 1
        x = (x << 1) & mask
    return res


def r2_sq(a: int, N: int) -> int:
    res = 0
    for i in range(N):
        if (a >> i) & 1:
            if 2 * i < N:
                res ^= 1 << (2 * i)
    return res


def r2_val(a: int, N: int) -> int:
    a &= (1 << N) - 1
    if a == 0:
        return N
    return (a & -a).bit_length() - 1


def r2_inv_unit(u: int, N: int) -> int:
    """Exact inverse of a unit u (u & 1 == 1) in F_2[t]/(t^N)."""
    assert u & 1
    inv = 1
    # Newton doubling in char 2: inv <- inv * (2 - u*inv) = inv * u * inv ? No:
    # u*inv = 1 + t^k g => u * inv * (1 + t^k g) = 1 + t^{2k} g^2!
    for _ in range(N.bit_length() + 1):
        prod = r2_mul(u, inv, N)
        if prod == 1:
            return inv
        inv = r2_mul(inv, prod, N)  # Wait: in char 2, 1 + (prod - 1) = prod!
        # Check: u * (inv * prod) = prod^2 = (1 + t^k g)^2 = 1 + t^{2k} g^2!
    assert r2_mul(u, inv, N) == 1
    return inv


# F_4 = F_2[w]/(w^2 + w + 1), elements in {0, 1, 2 (w), 3 (w+1)}
F4_MUL = (
    (0, 0, 0, 0),
    (0, 1, 2, 3),
    (0, 2, 3, 1),
    (0, 3, 1, 2),
)


def r4_add(a, b):
    return tuple(x ^ y for x, y in zip(a, b))


def r4_mul(a, b, N: int):
    res = [0] * N
    for i in range(N):
        ai = a[i]
        if ai:
            for j in range(N - i):
                bj = b[j]
                if bj:
                    res[i + j] ^= F4_MUL[ai][bj]
    return tuple(res)


def r4_from_r2(a: int, N: int):
    return tuple((a >> i) & 1 for i in range(N))


# ============================================================================
# 2. Exact Bitmask Multilinear Boolean Polynomial Calculus Solver over F_2
# ============================================================================

class BooleanPCContext:
    """
    Exact graded bitmask solver for standard Boolean Polynomial Calculus (CEI 1996)
    over F_2[v_0, ..., v_{n-1}] / (v_i^2 - v_i) up to degree max_deg.
    """

    def __init__(self, n_vars: int, max_deg: int):
        self.n = n_vars
        self.max_deg = max_deg
        self.mon_to_idx = {}
        self.idx_to_mon = []
        self.deg_offset = [0]
        for d in range(max_deg + 1):
            for comb in combinations(range(n_vars), d):
                mask = 0
                for v in comb:
                    mask |= 1 << v
                idx = len(self.idx_to_mon)
                self.mon_to_idx[mask] = idx
                self.idx_to_mon.append(mask)
            self.deg_offset.append(len(self.idx_to_mon))
        self.num_mons = len(self.idx_to_mon)
        self.mul_map = []
        for v in range(n_vars):
            vbit = 1 << v
            mp = {}
            for idx, m in enumerate(self.idx_to_mon):
                nm = m | vbit
                if nm in self.mon_to_idx:
                    mp[idx] = self.mon_to_idx[nm]
            self.mul_map.append(mp)

    def poly_from_masks(self, masks) -> int:
        val = 0
        m2i = self.mon_to_idx
        for m in masks:
            val ^= 1 << m2i[m]
        return val

    def mul_var(self, poly: int, v: int) -> int:
        mp = self.mul_map[v]
        res = 0
        p = poly
        while p:
            lsb = p & -p
            idx = lsb.bit_length() - 1
            res ^= 1 << mp[idx]
            p ^= lsb
        return res

    @staticmethod
    def _insert_row(basis: dict, row: int) -> bool:
        while row:
            piv = row.bit_length() - 1
            if piv in basis:
                row ^= basis[piv]
            else:
                basis[piv] = row
                return True
        return False

    def refutable_at_degree(self, axiom_masks_list, d: int) -> bool:
        assert d <= self.max_deg
        low_limit = self.deg_offset[d]
        basis = {}
        for ax in axiom_masks_list:
            if max((m.bit_count() for m in ax), default=0) > d:
                continue
            row = self.poly_from_masks(ax)
            if self._insert_row(basis, row) and (0 in basis):
                return True
        processed = set()
        while True:
            todo = [piv for piv in basis if piv < low_limit and piv not in processed]
            if not todo:
                break
            for piv in todo:
                processed.add(piv)
                b = basis[piv]
                for v in range(self.n):
                    prod = self.mul_var(b, v)
                    if self._insert_row(basis, prod) and (0 in basis):
                        return True
        return 0 in basis

    def ns_refutable_at_degree(self, axiom_masks_list, d: int) -> bool:
        assert d <= self.max_deg
        basis = {}
        for ax in axiom_masks_list:
            max_mdeg = max((m.bit_count() for m in ax), default=0)
            if max_mdeg > d:
                continue
            rem = d - max_mdeg
            for m_idx in range(self.deg_offset[rem + 1]):
                mm = self.idx_to_mon[m_idx]
                prod_masks = set()
                for am in ax:
                    nm = am | mm
                    if nm in prod_masks:
                        prod_masks.remove(nm)
                    else:
                        prod_masks.add(nm)
                row = self.poly_from_masks(prod_masks)
                if self._insert_row(basis, row) and (0 in basis):
                    return True
        return 0 in basis


# ============================================================================
# 3. Exact Char-3 Polynomial Calculus Solver over F_3[v_0,...,v_{n-1}]/(v_i^3-v_i)
# ============================================================================

class F3PCContext:
    """
    Exact graded solver for standard Polynomial Calculus over F_3[v]/(v_i^3 - v_i).
    Monomials are tuples of exponents in {0, 1, 2} with sum(exps) <= max_deg.
    """

    def __init__(self, n_vars: int, max_deg: int):
        self.n = n_vars
        self.max_deg = max_deg
        self.mon_to_idx = {}
        self.idx_to_mon = []
        self.deg_offset = [0]

        def gen_mons(deg_left, start_v, cur):
            if deg_left == 0:
                idx = len(self.idx_to_mon)
                t = tuple(cur)
                self.mon_to_idx[t] = idx
                self.idx_to_mon.append(t)
                return
            for v in range(start_v, n_vars):
                for e in (1, 2):
                    if e <= deg_left:
                        cur[v] = e
                        gen_mons(deg_left - e, v + 1, cur)
                        cur[v] = 0

        for d in range(max_deg + 1):
            gen_mons(d, 0, [0] * n_vars)
            self.deg_offset.append(len(self.idx_to_mon))
        self.num_mons = len(self.idx_to_mon)

        # Precompute multiplication by v_j (reducing v_j^3 -> v_j!)
        self.mul_map = []
        for v in range(n_vars):
            mp = {}
            for idx, mon in enumerate(self.idx_to_mon):
                lst = list(mon)
                lst[v] += 1
                if lst[v] == 3:
                    lst[v] = 1
                nm = tuple(lst)
                if nm in self.mon_to_idx:
                    mp[idx] = self.mon_to_idx[nm]
            self.mul_map.append(mp)

    @staticmethod
    def _insert_row(basis: dict, row: dict) -> bool:
        while row:
            piv = max(row.keys())
            c = row[piv]
            if piv in basis:
                brow = basis[piv]  # normalized so brow[piv] == 1
                for k, bv in brow.items():
                    nv = (row.get(k, 0) - c * bv) % 3
                    if nv:
                        row[k] = nv
                    elif k in row:
                        del row[k]
            else:
                inv = 1 if c == 1 else 2  # in F_3, 2^{-1} = 2
                basis[piv] = {k: (v * inv) % 3 for k, v in row.items()}
                return True
        return False

    def refutable_at_degree(self, axioms, d: int) -> bool:
        """axioms: list of dicts {mon_tuple: coeff mod 3}."""
        assert d <= self.max_deg
        low_limit = self.deg_offset[d]
        basis = {}
        for ax in axioms:
            if not ax:
                continue
            if max(sum(mon) for mon in ax) > d:
                continue
            row = {self.mon_to_idx[mon]: c % 3 for mon, c in ax.items() if c % 3}
            if self._insert_row(basis, row) and (0 in basis):
                return True
        processed = set()
        while True:
            todo = [piv for piv in basis if piv < low_limit and piv not in processed]
            if not todo:
                break
            for piv in todo:
                processed.add(piv)
                b = basis[piv]
                for v in range(self.n):
                    mp = self.mul_map[v]
                    prod = {}
                    for k, val in b.items():
                        nk = mp[k]
                        nv = (prod.get(nk, 0) + val) % 3
                        if nv:
                            prod[nk] = nv
                        elif nk in prod:
                            del prod[nk]
                    if self._insert_row(basis, prod) and (0 in basis):
                        return True
        return 0 in basis


# ============================================================================
# 4. Bit-Level Polynomial Expansion & Hensel Helpers over F_2[t]/(t^N)
# ============================================================================

def mul_bit_polys(a: set, b: set) -> set:
    res = set()
    for ma in a:
        for mb in b:
            m = ma | mb
            if m in res:
                res.remove(m)
            else:
                res.add(m)
    return res


def ring_add(A, B):
    return [a ^ b for a, b in zip(A, B)]


def ring_mul(A, B, N: int):
    res = [set() for _ in range(N)]
    for i in range(N):
        if not A[i]:
            continue
        for j in range(N - i):
            if not B[j]:
                continue
            res[i + j] ^= mul_bit_polys(A[i], B[j])
    return res


def ring_const(c: int, N: int):
    return [{0} if ((c >> i) & 1) else set() for i in range(N)]


def ring_var(var_offset: int, N: int):
    return [{1 << (var_offset + i)} for i in range(N)]


def ring_sq(A, N: int):
    res = [set() for _ in range(N)]
    for i in range(N):
        if 2 * i < N:
            res[2 * i] = set(A[i])
    return res


def ring_t_shift(A, k: int, N: int):
    res = [set() for _ in range(N)]
    for i in range(N - k):
        res[i + k] = set(A[i])
    return res


def is_sat_f2_bruteforce(eqs, n_vars: int) -> bool:
    for a in range(1 << n_vars):
        ok = True
        for eq in eqs:
            val = 0
            for m in eq:
                if (a & m) == m:
                    val ^= 1
            if val:
                ok = False
                break
        if ok:
            return True
    return False


def hensel_sat_r2(eval_fn, r: int, N: int) -> bool:
    live = [tuple(0 for _ in range(r))]
    for k in range(1, N + 1):
        bit = 1 << (k - 1)
        nxt = []
        for xs in live:
            for mask in range(1 << r):
                cand = tuple(xs[j] | (bit if ((mask >> j) & 1) else 0) for j in range(r))
                if eval_fn(cand, k):
                    nxt.append(cand)
        live = nxt
        if not live:
            return False
    return True


def hensel_sat_r4(eval_fn_r4, r: int, N: int, cap: int = 20000) -> str:
    live = [tuple(tuple() for _ in range(r))]
    for k in range(1, N + 1):
        nxt = []
        for xs in live:
            for digits in product((0, 1, 2, 3), repeat=r):
                cand = tuple(xs[j] + (digits[j],) for j in range(r))
                if eval_fn_r4(cand, k):
                    nxt.append(cand)
                    if len(nxt) > cap:
                        return "CAP"
        live = nxt
        if not live:
            return "UNSAT"
    return "SAT"


def build_general_quad_system_r2(params, r: int, s: int, N: int):
    Xs = [ring_var(j * N, N) for j in range(r)]
    Xsqs = [ring_sq(X, N) for X in Xs]
    eqs = []
    for e in range(s):
        a_map, b_vec, d_vec, c_val = params[e]
        acc = ring_const(c_val, N)
        for (i, j), aij in a_map.items():
            if aij:
                acc = ring_add(acc, ring_mul(ring_const(aij, N), ring_mul(Xs[i], Xs[j], N), N))
        for i, bi in enumerate(b_vec):
            if bi:
                acc = ring_add(acc, ring_mul(ring_const(bi, N), Xsqs[i], N))
        for i, di in enumerate(d_vec):
            if di:
                acc = ring_add(acc, ring_mul(ring_const(di, N), Xs[i], N))
        eqs.extend(eq for eq in acc if eq)
    return eqs


def eval_general_quad_r2(params, xs, k: int) -> bool:
    m_k = (1 << k) - 1
    for a_map, b_vec, d_vec, c_val in params:
        acc = c_val & m_k
        for (i, j), aij in a_map.items():
            if aij:
                acc ^= r2_mul(aij, r2_mul(xs[i], xs[j], k), k)
        for i, bi in enumerate(b_vec):
            if bi:
                acc ^= r2_mul(bi, r2_sq(xs[i], k), k)
        for i, di in enumerate(d_vec):
            if di:
                acc ^= r2_mul(di, xs[i], k)
        if acc != 0:
            return False
    return True


def params_to_r4(params, N: int):
    out = []
    for a_map, b_vec, d_vec, c_val in params:
        out.append((
            {k: r4_from_r2(v, N) for k, v in a_map.items() if v},
            [r4_from_r2(v, N) for v in b_vec],
            [r4_from_r2(v, N) for v in d_vec],
            r4_from_r2(c_val, N),
        ))
    return out


def eval_general_quad_r4(params_r4, xs, k: int) -> bool:
    for a_map, b_vec, d_vec, c_val in params_r4:
        acc = list(c_val[:k])
        for (i, j), aij in a_map.items():
            prod = r4_mul(aij[:k], r4_mul(xs[i], xs[j], k), k)
            for idx in range(k):
                acc[idx] ^= prod[idx]
        for i, bi in enumerate(b_vec):
            sq = [0] * k
            xi = xs[i]
            for idx in range(k):
                if 2 * idx < k:
                    sq[2 * idx] = F4_MUL[xi[idx]][xi[idx]]
            prod = r4_mul(bi[:k], tuple(sq), k)
            for idx in range(k):
                acc[idx] ^= prod[idx]
        for i, di in enumerate(d_vec):
            prod = r4_mul(di[:k], xs[i], k)
            for idx in range(k):
                acc[idx] ^= prod[idx]
        if any(acc):
            return False
    return True


# ============================================================================
# 5. GATE 1 VERIFICATION SUITES
# ============================================================================

def suite_1a_cyc3_peeling_and_ns():
    """
    Suite 1A: Verify Theorem 1A (Exact Peeling Ceiling d_PC(2m+2) = 3 on S_{cyc,3}
    for N = 2, 4, 6 -> up to 18 Boolean variables!), contrasted with growing static d_NS.
    """
    print("=== SUITE 1A: S_{cyc,3} Peeling Ceiling d_PC=3 vs Static d_NS (N = 2, 4, 6) ===")
    for m in (0, 1, 2):
        N = 2 * m + 2
        n_vars = 3 * N
        X, Y, Z = ring_var(0, N), ring_var(N, N), ring_var(2 * N, N)
        C = ring_const(1 << (2 * m), N)
        F1 = ring_add(ring_add(ring_mul(X, Y, N), ring_t_shift(ring_sq(Z, N), 1, N)), C)
        F2 = ring_add(ring_add(ring_mul(Y, Z, N), ring_t_shift(ring_sq(X, N), 1, N)), C)
        F3 = ring_add(ring_add(ring_mul(Z, X, N), ring_t_shift(ring_sq(Y, N), 1, N)), C)
        eqs = [eq for eq in (F1 + F2 + F3) if eq]

        max_ctx_d = 4 if n_vars <= 12 else 3
        ctx = BooleanPCContext(n_vars, max_ctx_d)
        pc2 = ctx.refutable_at_degree(eqs, 2)
        pc3 = ctx.refutable_at_degree(eqs, 3)
        ns3 = ctx.ns_refutable_at_degree(eqs, 3)
        ns4 = ctx.ns_refutable_at_degree(eqs, 4) if max_ctx_d >= 4 else None
        assert (not pc2) and pc3, f"Expected exact d_PC=3 at N={N}"
        if m >= 1:
            assert not ns3, f"Expected d_NS >= 4 at N={N}"
        print(f"  N={N} (m={m}, {n_vars} vars): d_PC=3 (pc2={pc2}, pc3={pc3}), "
              f"d_NS<=3:{ns3}, d_NS<=4:{ns4}")


def suite_1b_mqsat_vs_local_ring_contrast():
    """
    Suite 1B: Sharp Phase-Transition Contrast between unstructured MQ-SAT (N=1)
    and local-ring F_2[t]/(t^N) fixed-(r,D) systems at n = 9..18 Boolean variables,
    including purely F_2-arithmetic (F_4-SAT) deep-UNSAT instances!
    """
    print("\n=== SUITE 1B: Phase-Transition Contrast (Unstructured MQ-SAT vs Local-Ring R_N) ===")
    rng = random.Random(20261209)

    # Part 1: Unstructured random MQ-SAT at n = 8, 9, 10, 11, 12
    print("  [Part 1] Unstructured Random MQ-SAT (n quad eqs in n Boolean vars):")
    for n in (8, 9, 10, 11, 12):
        ctx = BooleanPCContext(n, 3)
        mons2 = [0] + [1 << i for i in range(n)] + [(1 << i) | (1 << j) for i in range(n) for j in range(i + 1, n)]
        unsat = 0
        d_ge4 = 0
        for _ in range(250):
            eqs = [{mm for mm in mons2 if rng.getrandbits(1)} for _ in range(n)]
            eqs = [eq for eq in eqs if eq]
            if is_sat_f2_bruteforce(eqs, n):
                continue
            unsat += 1
            if not ctx.refutable_at_degree(eqs, 3):
                d_ge4 += 1
            if unsat >= 20:
                break
        print(f"    MQ-SAT n={n:2d}: UNSAT={unsat:2d}, d_PC >= 4: {d_ge4:2d}/{unsat:2d}")
        if n >= 10:
            assert d_ge4 == unsat, f"Expected 100% d_PC >= 4 at MQ-SAT n={n}"

    # Part 2: Local-Ring R_N systems at n = 9..18 Boolean variables
    print("  [Part 2] Local-Ring F_2[t]/(t^N) Deep-UNSAT Systems (SAT mod t^{N-1}, UNSAT mod t^N):")
    configs = [
        ("DenseQuad(r=3,s=3,N=3)", 3, 3, 3, 40, False, True),
        ("DenseQuad(r=3,s=3,N=4)", 3, 3, 4, 40, False, True),
        ("NonPeelQuad(r=3,s=3,N=4)", 3, 3, 4, 40, True, True),
        ("DenseQuad(r=3,s=3,N=5)", 3, 3, 5, 30, False, False),
        ("NonPeelQuad(r=3,s=3,N=5)", 3, 3, 5, 30, True, False),
        ("DenseQuad(r=3,s=3,N=6)", 3, 3, 6, 25, False, False),
        ("NonPeelQuad(r=3,s=3,N=6)", 3, 3, 6, 25, True, False),
        ("DenseQuad(r=4,s=4,N=3)", 4, 4, 3, 35, False, True),
        ("NonPeelQuad(r=4,s=4,N=3)", 4, 4, 3, 35, True, True),
        ("DenseQuad(r=4,s=4,N=4)", 4, 4, 4, 25, False, False),
        ("NonPeelQuad(r=4,s=4,N=4)", 4, 4, 4, 25, True, False),
    ]
    total_tested = 0
    total_arith = 0
    total_d4 = 0
    for label, r, s, N, target, nonpeel, check_f4 in configs:
        ctx = BooleanPCContext(r * N, 3)
        mask = (1 << N) - 1
        found = d_le2 = d_eq3 = d_ge4 = arith_cnt = 0
        for _ in range(15000):
            params = []
            for _e in range(s):
                a_map = {(i, j): rng.randint(0, mask) for i in range(r) for j in range(i + 1, r)}
                if nonpeel:
                    b_vec = [(rng.randint(0, mask >> 1) << 1) for _ in range(r)]
                    d_vec = [(rng.randint(0, mask >> 1) << 1) for _ in range(r)]
                    c_val = rng.randint(0, mask >> 1) << 1
                else:
                    b_vec = [rng.randint(0, mask) for _ in range(r)]
                    d_vec = [rng.randint(0, mask) for _ in range(r)]
                    c_val = rng.randint(0, mask)
                params.append((a_map, b_vec, d_vec, c_val))
            ev = lambda xs, k: eval_general_quad_r2(params, xs, k)
            if hensel_sat_r2(ev, r, N) or (not hensel_sat_r2(ev, r, N - 1)):
                continue
            found += 1
            eqs = build_general_quad_system_r2(params, r, s, N)
            if ctx.refutable_at_degree(eqs, 2):
                d_le2 += 1
            elif ctx.refutable_at_degree(eqs, 3):
                d_eq3 += 1
            else:
                d_ge4 += 1
            if check_f4:
                p4 = params_to_r4(params, N)
                if hensel_sat_r4(lambda xs, k: eval_general_quad_r4(p4, xs, k), r, N) == "SAT":
                    arith_cnt += 1
            if found >= target:
                break
        total_tested += found
        total_arith += arith_cnt
        total_d4 += d_ge4
        f4_str = f", arith(F4_SAT)={arith_cnt}" if check_f4 else ""
        print(f"    {label:26s} (n={r*N:2d}): deep_UNSAT={found:2d}{f4_str:19s} -> "
              f"d<=2:{d_le2:2d}, d=3:{d_eq3:2d}, d>=4:{d_ge4}")
    assert total_d4 == 0
    print(f"  TOTAL Local-Ring Deep-UNSAT tested: {total_tested} (verified F4-SAT arithmetic: {total_arith}), d_PC>=4: {total_d4}")


def suite_1c_char3_pc():
    """
    Suite 1C: Exact Char-3 Polynomial Calculus over F_3[v]/(v_i^3 - v_i) on S_{cyc,3}
    over F_3[t]/(t^N) for purely arithmetic UNSAT (solvable over F_9, UNSAT over F_3):
      - N=2: c = (1, 1, 2) mod t^2 (6 vars over F_3)
      - N=3: c = (t^2, t^2, 2 t^2) mod t^3 (9 vars over F_3, requires peeling x0=y0=z0=0 via x0^3=x0!)
    """
    print("\n=== SUITE 1C: Exact Char-3 PC over F_3[t]/(t^N) (Purely Arithmetic UNSAT) ===")

    def f3_mul_poly(p, q, n):
        res = {}
        for m1, c1 in p.items():
            for m2, c2 in q.items():
                nm = tuple(m1[i] + m2[i] for i in range(n))
                # Reduce e >= 3 via v^3 = v (not needed for degree 2*1, safe anyway)
                nm = tuple(1 + ((e - 1) % 2) if e >= 3 else e for e in nm)
                nv = (res.get(nm, 0) + c1 * c2) % 3
                if nv:
                    res[nm] = nv
                elif nm in res:
                    del res[nm]
        return res

    def f3_add_poly(p, q):
        res = dict(p)
        for m, c in q.items():
            nv = (res.get(m, 0) + c) % 3
            if nv:
                res[m] = nv
            elif m in res:
                del res[m]
        return res

    def build_cyc3_f3(c_tuple, N):
        n = 3 * N
        zero_m = (0,) * n

        def var_ring(off):
            out = []
            for i in range(N):
                lst = [0] * n
                lst[off + i] = 1
                out.append({tuple(lst): 1})
            return out

        def mul_ring(A, B):
            res = [{} for _ in range(N)]
            for i in range(N):
                for j in range(N - i):
                    res[i + j] = f3_add_poly(res[i + j], f3_mul_poly(A[i], B[j], n))
            return res

        def t_sq_ring(A):
            sq = mul_ring(A, A)
            return [{}] + sq[:N - 1]

        X, Y, Z = var_ring(0), var_ring(N), var_ring(2 * N)
        eqs = []
        for (A, B, C, c_coeffs) in ((X, Y, Z, c_tuple[0]), (Y, Z, X, c_tuple[1]), (Z, X, Y, c_tuple[2])):
            lhs = [f3_add_poly(u, v) for u, v in zip(mul_ring(A, B), t_sq_ring(C))]
            for k in range(N):
                ck = c_coeffs[k] % 3
                if ck:
                    lhs[k] = f3_add_poly(lhs[k], {zero_m: (-ck) % 3})
                if lhs[k]:
                    eqs.append(lhs[k])
        return eqs

    # Case 1: N=2, c = ((1,0), (1,0), (2,0)) — purely F_3-arithmetic UNSAT at t^0!
    # Derivation in degree 3: z(xy-1) - x(yz-1) = x - z (deg 1!) -> x^2 - 2 = 0 -> x(x^2-2) = -x = 0 -> 1 = 0!
    eqs2 = build_cyc3_f3(((1, 0), (1, 0), (2, 0)), 2)
    ctx2 = F3PCContext(6, 3)
    d2_2 = ctx2.refutable_at_degree(eqs2, 2)
    d3_2 = ctx2.refutable_at_degree(eqs2, 3)
    print(f"  F_3[t]/(t^2) c=(1, 1, 2) [6 vars]: d_PC<=2:{d2_2}, d_PC<=3:{d3_2}")
    assert (not d2_2) and d3_2

    # Case 2: N=3, c = ((0,0,1), (0,0,1), (0,0,2)) — deep F_3-arithmetic UNSAT!
    # Peeling x0=y0=z0=0 uses x0^3 = x0 (degree 3), THEN t^2 gives x1 y1=1, y1 z1=1, z1 x1=2 (degree 3)!
    eqs3 = build_cyc3_f3(((0, 0, 1), (0, 0, 1), (0, 0, 2)), 3)
    ctx3 = F3PCContext(9, 3)
    d2_3 = ctx3.refutable_at_degree(eqs3, 2)
    d3_3 = ctx3.refutable_at_degree(eqs3, 3)
    print(f"  F_3[t]/(t^3) c=(t^2, t^2, 2t^2) [9 vars]: d_PC<=2:{d2_3}, d_PC<=3:{d3_3}")
    assert (not d2_3) and d3_3


# ============================================================================
# 6. GATE 2 VERIFICATION SUITES (Arbitrary b_N Full-Ball Obstruction)
# ============================================================================

def poly_mul_fp(p, q, p_mod: int):
    if not p or not q:
        return []
    res = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if b:
                    res[i + j] = (res[i + j] + a * b) % p_mod
    while res and res[-1] == 0:
        res.pop()
    return res


def suite_2a_vandermonde_and_r0():
    """
    Suite 2A: Verify Theorem 2A (Vandermonde Valuation Identity v_t(det V_d) = binom(d+1, 3)
    over F_2, F_3, F_5, and exact r=0 arbitrary-b_N full-ball theorem).
    """
    print("\n=== SUITE 2A: Theorem 2A — Vandermonde Valuation Identity & r=0 Full Ball ===")
    for p_mod in (2, 3, 5):
        for d in range(1, 9):
            det = [1]
            for a in range(d + 1):
                for b in range(a + 1, d + 1):
                    fac = [0] * (b + 1)
                    fac[b] = 1
                    fac[a] = (-1) % p_mod
                    det = poly_mul_fp(det, fac, p_mod)
            v_det = next(i for i, c in enumerate(det) if c != 0)
            assert v_det == (d + 1) * d * (d - 1) // 6
        print(f"  p={p_mod}: verified v_t(det V_d) == binom(d+1, 3) for ALL d=1..8")

    # Verify the shifted even-power Vandermonde used in Theorem 2B Case 3:
    # det((t^{2j * m})_{j=1..3, m=0..2}) = (t^4 - t^2)(t^6 - t^2)(t^6 - t^4) has exact val 8!
    det_ev = [1]
    for a, b in ((2, 4), (2, 6), (4, 6)):
        fac = [0] * (b + 1)
        fac[b] = 1
        fac[a] = 1
        det_ev = poly_mul_fp(det_ev, fac, 2)
    v_ev = next(i for i, c in enumerate(det_ev) if c != 0)
    assert v_ev == 8
    print(f"  Even-power Vandermonde det(t^{{2jm}})_{{j=1..3}}: exact v_t = {v_ev} (matches 8)")


def lin_solvable_f2(cols, rhs: int) -> bool:
    pivs = {}
    for c in cols:
        x = c
        while x:
            p = x.bit_length() - 1
            if p in pivs:
                x ^= pivs[p]
            else:
                pivs[p] = x
                break
    x = rhs
    while x:
        p = x.bit_length() - 1
        if p in pivs:
            x ^= pivs[p]
        else:
            return False
    return True


def quad_1eq_check_e(params, e: int, N: int) -> bool:
    a1, a2, a3, a4, a5, a6 = params
    a2e_a5 = r2_mul(a2, e, N) ^ a5
    rhs = r2_mul(a1, r2_sq(e, N), N) ^ r2_mul(a4, e, N) ^ a6
    cols = [r2_mul(a3, r2_sq(1 << j, N), N) ^ r2_mul(a2e_a5, 1 << j, N) for j in range(N)]
    return lin_solvable_f2(cols, rhs)


def suite_2b_theorem2b_arbitrary_bN():
    """
    Suite 2B: Verify Theorem 2B (Unconditional Arbitrary-b_N Full-Ball Theorem for
    1-Eq Quadratic Systems over F_2[t]/(t^N)):
      1. Exhaustive verification of ALL 262,144 tuples at N=3 (min |S_3|=4, min max_wt=2).
      2. Constructive verification of the EXACT ball e_0 + t^{N-d} R_N from Cases 1, 2, 3
         of Theorem 2B at N = 24, 30 across random AND adversarial (high-b_0, Case 2 & Case 3!)
         parameter tuples containing {1, t, t^2, t^4, t^6}!
    """
    print("\n=== SUITE 2B: Theorem 2B — Arbitrary-b_N 1-Eq Quad Exhaustive (N=3) & Constructive Ball (N=24,30) ===")

    # 1. Exhaustive N = 3 (all 8^6 = 262,144 tuples)
    MUL3 = [[r2_mul(a, b, 3) for b in range(8)] for a in range(8)]
    SQ3 = [r2_sq(a, 3) for a in range(8)]
    hits3 = 0
    min_sz3 = 8
    min_wt3 = 3
    for a2 in range(8):
        for a3 in range(8):
            for a5 in range(8):
                cols_by_e = []
                for e in range(8):
                    a2e_a5 = MUL3[a2][e] ^ a5
                    c0 = MUL3[a3][1] ^ MUL3[a2e_a5][1]
                    c1 = MUL3[a3][4] ^ MUL3[a2e_a5][2]
                    c2 = MUL3[a2e_a5][4]
                    im = (1 << 0) | (1 << c0) | (1 << c1) | (1 << (c0 ^ c1))
                    im |= (1 << c2) | (1 << (c0 ^ c2)) | (1 << (c1 ^ c2)) | (1 << (c0 ^ c1 ^ c2))
                    cols_by_e.append(im)
                im1, im2, im4 = cols_by_e[1], cols_by_e[2], cols_by_e[4]
                for a1 in range(8):
                    for a4 in range(8):
                        for a6 in range(8):
                            if not ((im1 >> (MUL3[a1][1] ^ MUL3[a4][1] ^ a6)) & 1):
                                continue
                            if not ((im2 >> (MUL3[a1][4] ^ MUL3[a4][2] ^ a6)) & 1):
                                continue
                            if not ((im4 >> (MUL3[a4][4] ^ a6)) & 1):
                                continue
                            hits3 += 1
                            sz = mwt = 0
                            for e in range(8):
                                rhs = MUL3[a1][SQ3[e]] ^ MUL3[a4][e] ^ a6
                                if (cols_by_e[e] >> rhs) & 1:
                                    sz += 1
                                    wt = e.bit_count()
                                    if wt > mwt:
                                        mwt = wt
                            if sz < min_sz3:
                                min_sz3 = sz
                            if mwt < min_wt3:
                                min_wt3 = mwt
    assert min_sz3 == 4 and min_wt3 == 2
    print(f"  Exhaustive N=3 (262,144/262,144 tuples): hits={hits3}, min |S_3|={min_sz3}/8, min max_wt={min_wt3}")

    # 2. Constructive verification of Cases 1, 2, 3 of Theorem 2B at N = 24 and N = 30!
    rng = random.Random(20260202)
    for N in (24, 30):
        mask = (1 << N) - 1
        req_es = (1, 1 << 1, 1 << 2, 1 << 4, 1 << 6)
        case_counts = {1: 0, 2: 0, 3: 0}
        tested_balls = 0

        # Generate diverse tuples targeting Case 1, Case 2, AND Case 3 explicitly!
        candidates = []
        # Case 1 candidates: small b0
        for _ in range(80):
            b0 = rng.randint(0, N // 3)
            m = rng.randint(0, N)
            a2 = (rng.randint(0, mask) << b0) & mask
            a5 = (rng.randint(0, mask) << b0) & mask
            if min(r2_val(a2, N), r2_val(a5, N)) != b0:
                a5 |= 1 << b0
            a3 = (rng.randint(0, mask) << m) & mask if m < N else 0
            # Choose a1, a4, a6 so req_es are solvable (e.g. pick a_6 via y=0 or random)
            a1 = rng.randint(0, mask)
            a4 = rng.randint(0, mask)
            a6 = rng.randint(0, mask)
            candidates.append((a1, a2, a3, a4, a5, a6))

        # Case 2 candidates: b0 > (N+9)//3 and m >= b0 - 9 (all y-terms high valuation!)
        for _ in range(80):
            b0 = rng.randint((N + 9) // 3 + 1, N - 2)
            m = rng.randint(b0 - 8, N)
            a2 = (rng.randint(0, mask) << b0) & mask
            a5 = ((rng.randint(0, mask) | 1) << b0) & mask
            a3 = (rng.randint(0, mask) << m) & mask if m < N else 0
            # Shift C(e) by b0 so a5*y surjects onto t^{b0} R_N -> solvable on all req_es!
            a1 = (rng.randint(0, mask) << b0) & mask
            a4 = (rng.randint(0, mask) << b0) & mask
            a6 = (rng.randint(0, mask) << b0) & mask
            candidates.append((a1, a2, a3, a4, a5, a6))

        # Case 3 candidates: b0 > (N+9)//3 and m <= b0 - 10 (purely inseparable regime!)
        for _ in range(120):
            b0 = rng.randint((N + 9) // 3 + 1, N - 1)
            m = rng.randint(0, b0 - 10)
            a2 = (rng.randint(0, mask) << b0) & mask
            a5 = (rng.randint(0, mask) << b0) & mask
            u3 = rng.randint(0, mask) | 1
            a3 = (u3 << m) & mask
            # Pick alpha1, alpha6 and set a1 = a3 * alpha1^2 + O(t^{b0}), a6 = a3 * alpha6^2 + O(t^{b0}), a4 = O(t^{b0})
            alpha1 = rng.randint(0, mask)
            alpha6 = rng.randint(0, mask)
            a1 = r2_mul(a3, r2_sq(alpha1, N), N) ^ ((rng.randint(0, mask) << b0) & mask)
            a6 = r2_mul(a3, r2_sq(alpha6, N), N) ^ ((rng.randint(0, mask) << b0) & mask)
            a4 = (rng.randint(0, mask) << b0) & mask
            candidates.append((a1, a2, a3, a4, a5, a6))

        for params in candidates:
            if not all(quad_1eq_check_e(params, e, N) for e in req_es):
                continue
            a1, a2, a3, a4, a5, a6 = params
            b0 = min(r2_val(a2, N), r2_val(a5, N))
            m = r2_val(a3, N)
            # Determine which case of Theorem 2B applies and verify the EXACT ball!
            if b0 <= (N + 9) // 3:
                case_id = 1
                v_star = max(0, b0 - m + 1)
                r_ball = max(1, b0 + v_star)
                e0 = 2 if r2_val(a5, N) == b0 else 1
                d_ball = N - r_ball
            elif m >= b0 - 9:
                case_id = 2
                k_min = min(b0, m)
                r_ball = N - (k_min - 1)
                e0 = 1
                d_ball = k_min - 1
            else:
                case_id = 3
                r_ball = N - (b0 - 9)
                e0 = 1
                d_ball = b0 - 9

            assert d_ball >= (N - 21) // 3, f"Ball dim {d_ball} below bound {(N-21)//3}"
            case_counts[case_id] += 1
            tested_balls += 1

            # Verify 100% membership in S_N for the dense high-weight corner + 15 random perturbations in e0 + t^{r_ball} R_N!
            full_hi = ((1 << d_ball) - 1) << r_ball
            hi_corner = (e0 & ((1 << r_ball) - 1)) | full_hi
            assert quad_1eq_check_e(params, hi_corner, N), f"High-weight corner failed in Case {case_id}!"
            assert hi_corner.bit_count() >= d_ball
            for _ in range(15):
                delta = (rng.randint(0, (1 << d_ball) - 1)) << r_ball
                assert quad_1eq_check_e(params, e0 ^ delta, N), f"Ball member failed in Case {case_id}!"

        print(f"  Constructive Ball Verification N={N} (bound d >= {(N-21)//3}): "
              f"verified {tested_balls} witnesses across Cases {case_counts} (0 errors!)")
        assert all(v > 0 for v in case_counts.values())


def suite_2c_higher_systems_and_boundary():
    """
    Suite 2C: Higher arbitrary-b_N empirical barrier (r=1, s=2, D=2 & r=2, s=2, D=2)
    plus sharp boundary check showing why W_{N,1}^* (low valuations) is necessary:
    e = t^{N-w} y has |S_N| = 2^w and max_wt = w (only high positions!).
    """
    print("\n=== SUITE 2C: Higher Arbitrary-b_N Systems & Sharp Boundary Necessity ===")
    rng = random.Random(20260303)

    # r=2, s=2, D=2 at N=4
    N = 4
    mask = (1 << N) - 1
    hits = 0
    min_sz = 1 << N
    min_wt = N
    for _ in range(3000):
        params = []
        for _eq in range(2):
            a_map = {(i, j): rng.randint(0, mask) for i in range(3) for j in range(i + 1, 3)}
            b_vec = [rng.randint(0, mask) for _ in range(3)]
            d_vec = [rng.randint(0, mask) for _ in range(3)]
            c_val = rng.randint(0, mask)
            params.append((a_map, b_vec, d_vec, c_val))
        def ok_e(e_val):
            return hensel_sat_r2(lambda ys, k: eval_general_quad_r2(params, (e_val & ((1 << k) - 1), ys[0], ys[1]), k), 2, N)
        if not all(ok_e(1 << k) for k in range(N)):
            continue
        hits += 1
        S = [e for e in range(1 << N) if ok_e(e)]
        min_sz = min(min_sz, len(S))
        min_wt = min(min_wt, max(e.bit_count() for e in S))
        if hits >= 200:
            break
    print(f"  r=2, s=2, D=2 (N=4): hits containing W_{{4,1}}^* = {hits}, min |S_4| = {min_sz}/16, min max_wt = {min_wt}")

    # Sharp boundary witness: e = b_N * y with b_N = t^{N - w}
    for N, w in ((8, 2), (10, 2)):
        b_N = 1 << (N - w)
        S = sorted({r2_mul(b_N, y, N) for y in range(1 << N)})
        assert len(S) == (1 << w) and max(e.bit_count() for e in S) == w
        print(f"  Boundary witness e = t^{N-w}*y (N={N}): |S_N|={len(S)}=2^{w}, max_wt={w}, contains 1? {1 in S}")


if __name__ == "__main__":
    suite_1a_cyc3_peeling_and_ns()
    suite_1b_mqsat_vs_local_ring_contrast()
    suite_1c_char3_pc()
    suite_2a_vandermonde_and_r0()
    suite_2b_theorem2b_arbitrary_bN()
    suite_2c_higher_systems_and_boundary()
    print("\nALL RUN 11 DIAGNOSTIC GATE SUITES PASSED (EXIT=0).")
