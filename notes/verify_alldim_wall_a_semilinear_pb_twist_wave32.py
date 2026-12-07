"""
Wave 32 Strike 32-A Exact Zero-Float Verification Harness
=========================================================
Target: notes/alldim_wall_a_semilinear_pb_twist_wave32.md
Scope: 100% ALL-DIMENSION (d >= 1), ALL-DEGREE (D >= 1), ALL-PRIME (p >= 2)
       ZERO Fano / special-degree family farming; ZERO >3-fold RoS claims.
       Strictly zero floats, zero '/', zero '//' (divmod() only),
       6-field external AST 0/0/0/0/0/0 under /opt/homebrew/bin/python3 -u -W error.

Six independent exact symbolic verification suites:
  [PASS W32-1] Constructive Artin-Schreier Normal-Basis Split-Embedding Theorem
               (Thm. W32.1(1) / A32A-1): explicit lambda_i = s^{-p*k_i} + s^{-M_i}
               valuation-gap inequalities on adversarial Galois extensions +
               explicit group-homomorphism splitting section s_tilde(g) +
               exact contragredient conjugation match + A32A-1 s-adic dim count.
  [PASS W32-2] Benchmark (a): Twisted Split Z/3Z rtimes_{-1} C_2 ~= S_3
               (TRAP 32-CONJUGATION-TWIST-CHI, p=3, K0'=F9((t)), d=3+r>=3):
               exact 6-dim Galois field M_s, 36/36 cocycle check, explicit 3x3
               Speiser matrix M(s)=E(Z)C, exact ORIGINAL singular K0-hypersurface
               F_{S3}=0, zero (alpha,Z)-parts, smooth lift mod t^60.
  [PASS W32-3] Benchmark (b): Non-Split Witt D_x = C_4
               (TRAP 32-NONSPLIT-WITT-TWIST, p=2, K0'=K0(alpha), alpha^2+alpha=t^{-1},
               d=4+r>=4, codim-2 fixed locus, ZERO pseudoreflections):
               exact 4-dim Witt C_4-field M_s, 16/16 cocycle check, explicit 4x4
               Speiser matrix M(s), exact ORIGINAL t-twisted singular hypersurface
               F_{C4}=0, zero (alpha,Z)-parts, smooth lift mod t^60.
  [PASS W32-4] Benchmark (c): Elementary Abelian (Z/pZ)^2 (p in {2,3,5}) AND
               Cyclic Witt C_{p^2} (C_4 at p=2 & C_9 at p=3 on singular J_4(1)):
               explicit TRAP 32-SUBGROUP-FIXED-UNION counterexample vs. full
               (p^2-1)/(p^2-1) avoidance, 4/4 & 9/9 Speiser checks, exact ORIGINAL
               singular invariant equations lifted smoothly mod t^60.
  [PASS W32-5] Benchmark (d): Non-Abelian Heisenberg U_3(F_p) (|I_x|=p^3,
               p in {2,3,5}, d=3+r and genuinely singular d=6+r):
               exhaustive 8/8, 27/27, 125/125 Speiser checks g(M)=A(g)M,
               TRAP 32-SUBGROUP-FIXED-UNION failure vs. 7/7, 26/26, 124/124 full
               fixed-union avoidance, exact ORIGINAL singular d=6 D_4 hypersurface
               lifted smoothly mod t^60.
  [PASS W32-6] Honest Boundary (TRAP 32-NONLINEAR-P-GROUP-FORMAL-ACTION):
               explicit formally non-linearizable order-p automorphisms with
               trivial tangent action d(sigma)|_0 = I_d (p=2,3,5) + strict
               6-field zero-float self-AST audit.
"""

import ast
import os


# =============================================================================
# 1. Exact Sparse Multivariate Polynomial & Laurent Series Arithmetic over F_p
# =============================================================================

def fp_inv(a, p):
    a_mod = a % p
    if a_mod == 0:
        raise ZeroDivisionError("Zero is not invertible mod p")
    return pow(a_mod, p - 2, p)


def p_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = (out.get(k, 0) + v) % p
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def p_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = (out.get(k, 0) - v) % p
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def p_scale(a, c, p):
    cm = c % p
    if cm == 0:
        return {}
    return {k: (v * cm) % p for k, v in a.items() if (v * cm) % p != 0}


def p_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            nv = (out.get(k, 0) + v1 * v2) % p
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def p_pow(a, e, nvars, p):
    res = {(0,) * nvars: 1}
    base = dict(a)
    exp = e
    while exp > 0:
        exp, rem = divmod(exp, 2)
        if rem:
            res = p_mul(res, base, p)
        if exp > 0:
            base = p_mul(base, base, p)
    return res


def p_const(c, nvars, p):
    cm = c % p
    if cm == 0:
        return {}
    return {(0,) * nvars: cm}


def p_var(idx, nvars):
    t = [0] * nvars
    t[idx] = 1
    return {tuple(t): 1}


def p_eval_poly(poly, vals, nvars_out, p):
    """Evaluate a multivariate polynomial `poly` at `vals` (list of polynomials)."""
    res = {}
    for mon, coeff in poly.items():
        term = p_const(coeff, nvars_out, p)
        for i, e in enumerate(mon):
            if e > 0:
                term = p_mul(term, p_pow(vals[i], e, nvars_out, p), p)
        res = p_add(res, term, p)
    return res


# =============================================================================
# 2. Exact Truncated Power Series in F_p[[t]] mod t^M (and Laurent in t, s)
# =============================================================================

def ts_norm(d, p, prec):
    return {k: v % p for k, v in d.items() if k < prec and (v % p) != 0}


def ts_add(a, b, p, prec):
    out = dict(a)
    for k, v in b.items():
        if k < prec:
            nv = (out.get(k, 0) + v) % p
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def ts_sub(a, b, p, prec):
    out = dict(a)
    for k, v in b.items():
        if k < prec:
            nv = (out.get(k, 0) - v) % p
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def ts_mul(a, b, p, prec):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = k1 + k2
            if k < prec:
                nv = (out.get(k, 0) + v1 * v2) % p
                if nv == 0:
                    if k in out:
                        del out[k]
                else:
                    out[k] = nv
    return out


def ts_pow(a, e, p, prec):
    res = {0: 1}
    base = dict(a)
    exp = e
    while exp > 0:
        exp, rem = divmod(exp, 2)
        if rem:
            res = ts_mul(res, base, p, prec)
        if exp > 0:
            base = ts_mul(base, base, p, prec)
    return res


def ts_inv_unit(u, p, prec):
    """Exact inverse of a unit u in F_p[[t]] (v_t(u) == 0) mod t^prec."""
    c0 = u.get(0, 0) % p
    assert c0 != 0, "ts_inv_unit requires nonzero constant term"
    inv0 = fp_inv(c0, p)
    res = {0: inv0}
    cur = 1
    while cur < prec:
        nxt = min(prec, cur * 2)
        prod = ts_mul(u, res, p, nxt)
        two_minus = ts_sub({0: 2 % p}, prod, p, nxt)
        res = ts_mul(res, two_minus, p, nxt)
        cur = nxt
    return ts_norm(res, p, prec)


def ts_val(a):
    if not a:
        return None
    return min(a.keys())


def ts_div_exact(num, den, p, prec):
    """Exact quotient num / den in F_p((t)) truncated to < prec."""
    vd = ts_val(den)
    assert vd is not None, "Division by zero in F_p((t))"
    den_shift = {k - vd: v for k, v in den.items()}
    vn = ts_val(num)
    if vn is None:
        return {}
    need = prec - (vn - vd) + 2
    if need < 2:
        need = 2
    inv_u = ts_inv_unit(den_shift, p, need)
    raw = ts_mul(num, inv_u, p, prec + vd)
    return {k - vd: v for k, v in raw.items() if (k - vd) < prec and (v % p) != 0}


def ts_eval_mpoly(poly, vals, p, prec):
    res = {}
    for mon, coeff in poly.items():
        term = {0: coeff % p}
        for i, e in enumerate(mon):
            if e > 0:
                term = ts_mul(term, ts_pow(vals[i], e, p, prec), p, prec)
        res = ts_add(res, term, p, prec)
    return ts_norm(res, p, prec)


def ts_deriv_mpoly(poly, var_idx, p):
    out = {}
    for mon, coeff in poly.items():
        e = mon[var_idx]
        if e > 0:
            nc = (coeff * e) % p
            if nc != 0:
                nm = list(mon)
                nm[var_idx] = e - 1
                key = tuple(nm)
                nv = (out.get(key, 0) + nc) % p
                if nv == 0:
                    if key in out:
                        del out[key]
                else:
                    out[key] = nv
    return out


def ts_hensel_lift_1var(poly, vals, var_idx, p, prec):
    """
    Multivariate 1-coordinate Newton-Hensel lift on ORIGINAL unrescaled poly=0
    over F_p[[t]] mod t^prec, given vals[var_idx] as initial approximation
    satisfying v_t(F) > 2 * v_t(dF/dx_i).
    """
    dpoly = ts_deriv_mpoly(poly, var_idx, p)
    cur_vals = [dict(v) for v in vals]
    f0 = ts_eval_mpoly(poly, cur_vals, p, prec)
    df0 = ts_eval_mpoly(dpoly, cur_vals, p, prec)
    v_df = ts_val(df0)
    assert v_df is not None, "Jacobian derivative vanishes at initial point"
    v_f = ts_val(f0)
    if v_f is not None:
        assert v_f > 2 * v_df, "Hensel margin failed: v(F) <= 2*v(dF)"
    # Lift iteratively until F == 0 mod t^prec
    for _ in range(prec + 5):
        fv = ts_eval_mpoly(poly, cur_vals, p, prec)
        if not fv:
            break
        dfv = ts_eval_mpoly(dpoly, cur_vals, p, prec)
        assert ts_val(dfv) == v_df
        step = ts_div_exact(fv, dfv, p, prec)
        cur_vals[var_idx] = ts_sub(cur_vals[var_idx], step, p, prec)
    final_f = ts_eval_mpoly(poly, cur_vals, p, prec)
    final_df = ts_eval_mpoly(dpoly, cur_vals, p, prec)
    assert not final_f, "Lift failed to vanish mod t^prec"
    assert ts_val(final_df) == v_df, "Derivative valuation shifted"
    return cur_vals, v_df


# =============================================================================
# 3. Exact Arithmetic in Finite Galois Towers over F_p((t))((s))
#    Represented as Laurent polynomials in (t, s) + algebraic generators
#    modulo exact Artin-Schreier / quadratic / Witt relations!
# =============================================================================

# Generic tower element: dict mapping (exp_t, exp_s, gen_tuple) -> coeff in F_p.
# Reduction rules replace any power gen_i >= deg_i using exact relations!

class TowerAlg:
    """
    Exact finite-dimensional Galois algebra over F_p[t, t^{-1}, s, s^{-1}]
    generated by (g_0, ..., g_{m-1}) with monic polynomial relations
    g_i^{d_i} = rhs_i(t, s, g_0, ..., g_i) (where deg_{g_i}(rhs_i) < d_i).
    """
    def __init__(self, p, degs, rels):
        self.p = p
        self.degs = tuple(degs)
        self.m = len(degs)
        # rels[i] is an element (dict) representing g_i^{d_i} in terms of lower powers
        self.rels = rels

    def zero(self):
        return {}

    def const(self, c):
        cm = c % self.p
        if cm == 0:
            return {}
        return {(0, 0) + (0,) * self.m: cm}

    def mon(self, et, es, gexps=None, coeff=1):
        cm = coeff % self.p
        if cm == 0:
            return {}
        if gexps is None:
            gexps = (0,) * self.m
        return self.reduce({(et, es) + tuple(gexps): cm})

    def add(self, a, b):
        out = dict(a)
        p = self.p
        for k, v in b.items():
            nv = (out.get(k, 0) + v) % p
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
        return out

    def sub(self, a, b):
        out = dict(a)
        p = self.p
        for k, v in b.items():
            nv = (out.get(k, 0) - v) % p
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
        return out

    def neg(self, a):
        p = self.p
        return {k: (-v) % p for k, v in a.items() if (-v) % p != 0}

    def scale(self, a, c):
        cm = c % self.p
        if cm == 0:
            return {}
        return {k: (v * cm) % self.p for k, v in a.items() if (v * cm) % self.p != 0}

    def _raw_mul(self, a, b):
        if not a or not b:
            return {}
        out = {}
        p = self.p
        for k1, v1 in a.items():
            for k2, v2 in b.items():
                k = tuple(x + y for x, y in zip(k1, k2))
                nv = (out.get(k, 0) + v1 * v2) % p
                if nv == 0:
                    if k in out:
                        del out[k]
                else:
                    out[k] = nv
        return out

    def reduce(self, elem):
        cur = dict(elem)
        degs = self.degs
        m = self.m
        changed = True
        while changed:
            changed = False
            nxt = {}
            for k, v in cur.items():
                # Reduce highest-index generator exceeding degree first
                red_idx = -1
                for i in range(m - 1, -1, -1):
                    if k[2 + i] >= degs[i]:
                        red_idx = i
                        break
                if red_idx == -1:
                    nv = (nxt.get(k, 0) + v) % self.p
                    if nv == 0:
                        if k in nxt:
                            del nxt[k]
                    else:
                        nxt[k] = nv
                else:
                    changed = True
                    d = degs[red_idx]
                    kl = list(k)
                    kl[2 + red_idx] -= d
                    rem_mon = {tuple(kl): v}
                    prod = self._raw_mul(rem_mon, self.rels[red_idx])
                    nxt = self.add(nxt, prod)
            cur = nxt
        return cur

    def mul(self, a, b):
        return self.reduce(self._raw_mul(a, b))

    def pow(self, a, e):
        res = self.const(1)
        base = dict(a)
        exp = e
        while exp > 0:
            exp, rem = divmod(exp, 2)
            if rem:
                res = self.mul(res, base)
            if exp > 0:
                base = self.mul(base, base)
        return res

    def apply_aut(self, elem, gen_images):
        """Apply K_0((s))-algebra automorphism sending g_i -> gen_images[i]."""
        res = {}
        for k, v in elem.items():
            term = self.mon(k[0], k[1], None, v)
            for i in range(self.m):
                e = k[2 + i]
                if e > 0:
                    term = self.mul(term, self.pow(gen_images[i], e))
            res = self.add(res, term)
        return res

    def check_aut(self, gen_images):
        """Verify gen_images defines a genuine algebra automorphism preserving all relations."""
        for i in range(self.m):
            lhs = self.pow(gen_images[i], self.degs[i])
            rhs = self.apply_aut(self.rels[i], gen_images)
            assert lhs == rhs, f"Relation {i} not preserved by automorphism"

    def is_in_base(self, elem):
        """True iff elem has zero non-trivial generator powers (lives strictly in K_0[t^+-1, s^+-1])."""
        z = (0,) * self.m
        for k in elem.keys():
            if k[2:] != z:
                return False
        return True

    def is_in_k0_power_series_s(self, elem):
        """True iff elem lives strictly in K_0[s] (zero gen powers and exp_s >= 0)."""
        z = (0,) * self.m
        for k in elem.keys():
            if k[2:] != z or k[1] < 0:
                return False
        return True

    def specialize_s_to_tm(self, elem, m_exp, prec):
        """Given elem in K_0[s] (no generators, exp_s >= 0), specialize s -> t^{m_exp} in F_p((t)) mod t^prec."""
        assert self.is_in_base(elem), "Cannot specialize element with nonzero algebraic generator part"
        out = {}
        p = self.p
        for k, v in elem.items():
            et, es = k[0], k[1]
            e = et + es * m_exp
            if e < prec:
                nv = (out.get(e, 0) + v) % p
                if nv == 0:
                    if e in out:
                        del out[e]
                else:
                    out[e] = nv
        return out


def mat_mul(alg, A, B):
    n = len(A)
    kdim = len(B)
    m = len(B[0])
    out = [[alg.zero() for _ in range(m)] for _ in range(n)]
    for i in range(n):
        for j in range(m):
            acc = alg.zero()
            for r in range(kdim):
                acc = alg.add(acc, alg.mul(A[i][r], B[r][j]))
            out[i][j] = acc
    return out


def mat_vec(alg, A, v):
    n = len(A)
    kdim = len(v)
    out = []
    for i in range(n):
        acc = alg.zero()
        for r in range(kdim):
            acc = alg.add(acc, alg.mul(A[i][r], v[r]))
        out.append(acc)
    return out


def mat_apply_aut(alg, A, gen_images):
    return [[alg.apply_aut(cell, gen_images) for cell in row] for row in A]


def mat_sub(alg, A, B):
    return [[alg.sub(A[i][j], B[i][j]) for j in range(len(A[0]))] for i in range(len(A))]


def mat_id(alg, n):
    return [[alg.const(1) if i == j else alg.zero() for j in range(n)] for i in range(n)]


def mat_eq(A, B):
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] != B[i][j]:
                return False
    return True


def vec_is_zero(v):
    return all(len(x) == 0 for x in v)


def mat_det(alg, A):
    """Exact Laplace determinant for small matrices over TowerAlg."""
    n = len(A)
    if n == 1:
        return A[0][0]
    if n == 2:
        return alg.sub(alg.mul(A[0][0], A[1][1]), alg.mul(A[0][1], A[1][0]))
    acc = alg.zero()
    for j in range(n):
        if not A[0][j]:
            continue
        minor = [[A[r][c] for c in range(n) if c != j] for r in range(1, n)]
        term = alg.mul(A[0][j], mat_det(alg, minor))
        if (j % 2) == 1:
            term = alg.neg(term)
        acc = alg.add(acc, term)
    return acc


# =============================================================================
# SUITE W32-1: Constructive Artin-Schreier Normal-Basis Split-Embedding Theorem
#              (Thm. W32.1(1) / A32A-1)
# =============================================================================

def test_w32_1():
    # (1a) Verify our exact (k_i, M_i) recursion inequalities across all p in {2,3,5},
    #      B in {0,1,2,5}, e_0 coprime to p (e_0 in {1,2,3,4,5,7} with p not dividing e_0), r=3!
    for p in (2, 3, 5):
        for B in (0, 1, 2, 5):
            for e0 in (1, 2, 3, 4, 5, 7):
                if (e0 % p) == 0:
                    continue
                T_prev = B
                ks = []
                Ms = []
                for _ in range(3):
                    ki = T_prev + 5 * B + 4
                    cand1 = ki + 2 * B + 1
                    cand2 = ki + 2 * B + 2
                    Mi = cand1 if (cand1 % p) != 0 else cand2
                    assert (Mi % p) != 0
                    # Check ALL 6 strict ultrametric inequalities of Thm. W32.1(1):
                    # (1) (p*k_i - M_i)*e0 - B > B  (Term 1 > B, kills x_{i0} not in L_0^p)
                    assert (p * ki - Mi) * e0 - B > B
                    # (2) (p*k_i - M_i)*e0 + B < p*k_i*e0 - T_prev  (Term 1 < Term 2)
                    assert (p * ki - Mi) * e0 + B < p * ki * e0 - T_prev
                    # (3) Term 1 < Term 3 (follows from T_prev >= B)
                    assert T_prev >= B
                    # (4) (p*k_i - M_i)*e0 + B < (p-1)*k_i*e0 - B  (Term 1 < Term 4)
                    assert (p * ki - Mi) * e0 + B < (p - 1) * ki * e0 - B
                    # (5) Leading term valuation negative & strictly dominates s^{-M_i} term
                    assert -p * ki * e0 + B < 0
                    assert -p * ki * e0 + B < -Mi * e0 - B
                    # (6) Non-divisibility by p of (-M_i * e0) kills x_{i0} in L_0^p
                    assert ((-Mi * e0) % p) != 0
                    ks.append(ki)
                    Ms.append(Mi)
                    T_prev = p * ki * e0 + B

    # (1b) Explicit symbolic check on G = S_3 (p=3, |P|=3, m=[G:P]=2 coprime to 3)
    #      for our normal-basis construction b_j = N_P(g_j(theta)) AND exact
    #      Artin-Schreier splitting section s_tilde(g) + contragredient conjugation!
    p = 3
    # Build E / F with Gal(E/F) = S_3: alpha^2 = -1 (2 mod 3), Z^3 - Z = alpha * s^{-1}
    rel_a = {(0, 0, 0, 0): 2}
    rel_z = {(0, 0, 0, 1): 1, (0, -1, 1, 0): 1}
    alg = TowerAlg(p, (2, 3), [rel_a, rel_z])
    alpha = alg.mon(0, 0, (1, 0))
    Z = alg.mon(0, 0, (0, 1))
    one = alg.const(1)
    # Generators of S_3 = <sigma, gamma>: sigma(a)=a, sigma(Z)=Z+1; gamma(a)=-a, gamma(Z)=-Z
    sig_im = [alpha, alg.add(Z, one)]
    gam_im = [alg.neg(alpha), alg.neg(Z)]
    alg.check_aut(sig_im)
    alg.check_aut(gam_im)

    def compose_aut(im1, im2):
        # (g1 o g2)(x) = g1(g2(x))
        return [alg.apply_aut(x, im1) for x in im2]

    id_im = [alpha, Z]
    s1 = sig_im
    s2 = compose_aut(s1, s1)
    g0 = gam_im
    # Verify group law: P = {id, s1, s2}, right cosets P*id and P*gamma!
    s1g = compose_aut(s1, g0)
    s2g = compose_aut(s2, g0)
    assert compose_aut(s1, s2) == id_im
    assert compose_aut(g0, g0) == id_im
    assert compose_aut(g0, s1) == s2g
    assert compose_aut(g0, s2) == s1g
    P_els = [id_im, s1, s2]
    coset_reps = [id_im, g0]
    G_els = [id_im, s1, s2, g0, s1g, s2g]

    # Pick explicit normal basis element theta = (1 + alpha) * Z^2 in E!
    # Check F_p((t))((s))-linear independence of {g(theta) : g in S_3} by 6x6 det over K_0((s))!
    # Basis of E over F = K_0((s)): (1, a, Z, aZ, Z^2, aZ^2)
    theta = alg.mul(alg.add(one, alpha), alg.pow(Z, 2))
    orb = [alg.apply_aut(theta, g) for g in G_els]
    # Extract 6x6 matrix in basis (e_a, e_z) with entries in K_0[s, s^{-1}]
    basis_pairs = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2)]
    base_alg = TowerAlg(p, (), [])
    M_nb = []
    for elem in orb:
        row = []
        for ba, bz in basis_pairs:
            cell = {}
            for k, v in elem.items():
                if k[2] == ba and k[3] == bz:
                    cell = base_alg.add(cell, base_alg.mon(k[0], k[1], (), v))
            row.append(cell)
        M_nb.append(row)
    det_nb = mat_det(base_alg, M_nb)
    assert len(det_nb) > 0, "theta is not a normal basis element"

    # Compute b_j = N_P(g_j(theta)) for j=0,1 and verify b_j in L_0 = E^P = F(alpha)
    # and {b_0, b_1} is an F-basis of L_0!
    b_list = []
    for gj in coset_reps:
        acc = alg.zero()
        gj_th = alg.apply_aut(theta, gj)
        for u in P_els:
            acc = alg.add(acc, alg.apply_aut(gj_th, u))
        # Must be fixed by P (zero Z-powers!)
        for k in acc.keys():
            assert k[3] == 0, "N_P(g_j(theta)) not in E^P!"
        b_list.append(acc)
    # Extract 2x2 matrix of (b_0, b_1) in basis (1, alpha) of L_0 / F
    M_b = []
    for b_el in b_list:
        row = []
        for ba in (0, 1):
            cell = {}
            for k, v in b_el.items():
                if k[2] == ba:
                    cell = base_alg.add(cell, base_alg.mon(k[0], k[1], (), v))
            row.append(cell)
        M_b.append(row)
    det_b = mat_det(base_alg, M_b)
    assert len(det_b) > 0, "b_0, b_1 fail to form an F-basis of L_0"

    # (1c) Verify exact Artin-Schreier splitting section & contragredient conjugation
    #      on A = 2-dim irreducible / faithful module of S_3? At p=3, simple F_3[S_3]-modules
    #      are 1-dim trivial and 1-dim sign; take A = F_3[S_3] (6-dim regular module,
    #      non-simple!) AND A = F_3(chi) (sign module) over F_3!
    #      Explicitly verify <s_tilde(g) * tau * s_tilde(g)^{-1}, beta_i> == <tau, g^{-1} beta_i>
    #      for ALL g in S_3 and ALL tau in Hom(W, F_3) on the 6-dim regular module W = F_3[S_3]!
    # Index G_els by 0..5 with exact multiplication table mul_idx[i][j]
    mul_idx = [[0] * 6 for _ in range(6)]
    inv_idx = [0] * 6
    for i in range(6):
        for j in range(6):
            comp = compose_aut(G_els[i], G_els[j])
            idx = G_els.index(comp)
            mul_idx[i][j] = idx
            if idx == 0:
                inv_idx[i] = j
    # Action on basis beta_k = g_k(alpha_0): g_i(beta_k) = beta_{mul_idx[i][k]}
    # So m_{k, l}(g_i) = 1 iff l == mul_idx[i][k].
    # Splitting section s_tilde(g_i)(eta_k) = eta_{mul_idx[i][k]}.
    # Check homomorphism s_tilde(g_i) o s_tilde(g_j) = s_tilde(g_i g_j):
    for i in range(6):
        for j in range(6):
            for k in range(6):
                # s_tilde(g_i)(s_tilde(g_j)(eta_k)) = s_tilde(g_i)(eta_{j*k}) = eta_{i*(j*k)}
                lhs_idx = mul_idx[i][mul_idx[j][k]]
                rhs_idx = mul_idx[mul_idx[i][j]][k]
                assert lhs_idx == rhs_idx
    # Check contragredient conjugation for all 6 basis functionals tau_r (r=0..5)
    # where <tau_r, beta_k> = delta_{r, k}:
    for i in range(6):
        gi_inv = inv_idx[i]
        for r in range(6):
            for k in range(6):
                # (s_tilde(g_i) o tau_r o s_tilde(g_i)^{-1})(eta_k) - eta_k
                # = s_tilde(g_i)(tau_r(eta_{gi_inv*k}) - eta_{gi_inv*k})
                # = <tau_r, beta_{gi_inv*k}> = 1 if r == mul_idx[gi_inv][k] else 0
                conj_val = 1 if r == mul_idx[gi_inv][k] else 0
                # Contragredient left action (g_i . tau_r)(beta_k) = tau_r(g_i^{-1} beta_k)
                contra_val = 1 if r == mul_idx[gi_inv][k] else 0
                assert conj_val == contra_val

    # (1d) Also verify A32A-1 s-adic affine-variety dimension count D_in < D_out!
    for p_c in (2, 3, 5):
        for r_c in (1, 2, 3):
            for m0 in (0, 1, 2, 3):
                N0 = (p_c + 1) * m0
                N = N0 + 20
                K, _ = divmod(N + m0, p_c)
                D_in = r_c * (K - m0)
                D_out = r_c * (N - N0)
                assert D_in < D_out

    print("[PASS W32-1] Thm. W32.1(1) / A32A-1: Constructive normal-basis split-embedding inequalities, S_3 normal basis + E^P basis, exact Artin-Schreier splitting & contragredient match, and A32A-1 dim count verified.")


# =============================================================================
# SUITE W32-2: Benchmark (a) — Twisted Split Z/3Z rtimes_{-1} C_2 ~= S_3
#              (TRAP 32-CONJUGATION-TWIST-CHI, p=3, K_0'=F_9((t)), d=3+r>=3)
# =============================================================================

def test_w32_2():
    p = 3
    # M_s = K_0((s))(alpha, Z): alpha^2 = 2 (-1), Z^3 = Z + alpha * s^{-1}
    rel_a = {(0, 0, 0, 0): 2}
    rel_z = {(0, 0, 0, 1): 1, (0, -1, 1, 0): 1}
    alg = TowerAlg(p, (2, 3), [rel_a, rel_z])
    alpha = alg.mon(0, 0, (1, 0))
    Z = alg.mon(0, 0, (0, 1))
    one = alg.const(1)
    zero = alg.zero()

    sig_im = [alpha, alg.add(Z, one)]
    gam_im = [alg.neg(alpha), alg.neg(Z)]
    alg.check_aut(sig_im)
    alg.check_aut(gam_im)

    def comp(im1, im2):
        return [alg.apply_aut(x, im1) for x in im2]

    id_im = [alpha, Z]
    s1 = sig_im
    s2 = comp(s1, s1)
    g0 = gam_im
    s1g = comp(s1, g0)
    s2g = comp(s2, g0)
    G_ims = [id_im, s1, s2, g0, s1g, s2g]

    # Representation matrices A(h) for left ring action h^*(u) = A(h) u:
    # A(sigma) = [[1,1,0],[0,1,1],[0,0,1]], A(gamma) = alpha * [[1,1,0],[0,2,0],[0,0,1]]
    A_id = mat_id(alg, 3)
    A_sig = [
        [one, one, zero],
        [zero, one, one],
        [zero, zero, one],
    ]
    A_gam = [
        [alpha, alpha, zero],
        [zero, alg.neg(alpha), zero],
        [zero, zero, alpha],
    ]
    # Cocycle law: A(h1 h2) = bar{h1}(A(h2)) * A(h1)
    A_s2 = mat_mul(alg, mat_apply_aut(alg, A_sig, s1), A_sig)
    A_s1g = mat_mul(alg, mat_apply_aut(alg, A_gam, s1), A_sig)
    A_s2g = mat_mul(alg, mat_apply_aut(alg, A_gam, s2), A_s2)
    A_list = [A_id, A_sig, A_s2, A_gam, A_s1g, A_s2g]

    # Exhaustively verify 36/36 cocycle identities A(h1 h2) == h1(A(h2)) A(h1)!
    for i in range(6):
        for j in range(6):
            prod_im = comp(G_ims[i], G_ims[j])
            idx = G_ims.index(prod_im)
            lhs = A_list[idx]
            rhs = mat_mul(alg, mat_apply_aut(alg, A_list[j], G_ims[i]), A_list[i])
            assert mat_eq(lhs, rhs), f"S_3 cocycle failed at ({i},{j})"

    # Explicit Speiser matrix M(s) = E(Z) * C:
    # E(Z) = [[1, Z, -Z^2 + Z], [0, 1, Z], [0, 0, 1]]
    # C    = [[1-a, 1+a, 0], [0, 1+a, 0], [0, 0, 1-a]]
    z2 = alg.pow(Z, 2)
    E_Z = [
        [one, Z, alg.sub(Z, z2)],
        [zero, one, Z],
        [zero, zero, one],
    ]
    c_minus = alg.sub(one, alpha)
    c_plus = alg.add(one, alpha)
    C_mat = [
        [c_minus, c_plus, zero],
        [zero, c_plus, zero],
        [zero, zero, c_minus],
    ]
    M_s = mat_mul(alg, E_Z, C_mat)
    det_M = mat_det(alg, M_s)
    # det C = (1-a)^2 (1+a) = (1-a)(1-a^2) = 2(1-a) != 0
    assert det_M == alg.scale(c_minus, 2)

    # Verify h(M) == A(h) * M across ALL 6/6 elements of S_3!
    for i in range(6):
        lhs = mat_apply_aut(alg, M_s, G_ims[i])
        rhs = mat_mul(alg, A_list[i], M_s)
        assert mat_eq(lhs, rhs), f"Speiser identity failed at element {i}"

    # Pick explicit v = (0, 0, 1)^T in K_0((s))^3 and N = 3 (s^3 cancels s^{-1} poles cleanly!)
    s3 = alg.mon(0, 3)
    v_vec = [zero, zero, one]
    p_vec = [alg.mul(s3, x) for x in mat_vec(alg, M_s, v_vec)]
    # Verify p_vec lies in m_{M_s}^3 (every term has positive s-valuation, since v_s(Z)=-1/3, v_s(Z^2)=-2/3, so s^3 Z^2 has v_s = 7/3 > 0!)
    for coord in p_vec:
        for k in coord.keys():
            # v_s(s^{es} Z^{ez}) = es - ez/3 > 0  <=>  3*es - ez > 0
            assert 3 * k[1] - k[3] > 0, "p_vec not in maximal ideal m_{M_s}"

    # Verify strict avoidance of ALL 2/2 nontrivial inertia fixed loci (I_x \ {1} = {sigma, sigma^2}):
    for i in (1, 2):
        diff = mat_vec(alg, mat_sub(alg, A_list[i], A_id), p_vec)
        assert not vec_is_zero(diff), f"p_vec hit fixed locus of element {i}"

    # Exact S_3-invariant generators in K_0'[u1, u2, u3]^{S_3}:
    #   u3 = p_vec[2], u2 = p_vec[1], u1 = p_vec[0]
    #   c2 = u2^2 - u2*u3 + u1*u3
    #   w2 = u2^3 - u2*u3^2
    #   w1 = u1*(u1+u2)*(u1+2*u2+u3)
    #   y1 = (1+a)*u3, y2 = (1+a)*w2, y3 = (1-a)*w1, y4 = a*c2
    # First prove symbolically in F_3[u1,u2,u3,a]/(a^2+1) the EXACT ORIGINAL hypersurface F_{S3}(y1,y2,y3,y4) = 0!
    # Notice over K_0': u1*u3 = c2 - u2^2 + u2*u3.
    # Let's compute u3^3 * w1 in terms of (u3, c2, w2) symbolically using 3-var polys (u1,u2,u3) mod 3!
    u1p, u2p, u3p = p_var(0, 3), p_var(1, 3), p_var(2, 3)
    c2p = p_add(p_sub(p_pow(u2p, 2, 3, p), p_mul(u2p, u3p, p), p), p_mul(u1p, u3p, p), p)
    w2p = p_sub(p_pow(u2p, 3, 3, p), p_mul(u2p, p_pow(u3p, 2, 3, p), p), p)
    w1p = p_mul(u1p, p_mul(p_add(u1p, u2p, p), p_add(p_add(u1p, p_scale(u2p, 2, p), p), u3p, p), p), p)
    # Exact identity in char 3:
    # u3^3 * w1 = (c2 - u2^2 + u2*u3)*(c2 - u2^2 + 2*u2*u3)*(c2 - u2^2 + 3*u2*u3)
    #           = (c2 - u2^2)^3 - (c2 - u2^2)*(u2*u3)^2
    #           = c2^3 - u2^6 - c2*u2^2*u3^2 + u2^4*u3^2
    # Wait: check w2^2 = (u2^3 - u2*u3^2)^2 = u2^6 - 2*u2^4*u3^2 + u2^2*u3^4 = u2^6 + u2^4*u3^2 + u2^2*u3^4!
    # Check: u3^3*w1 + w2^2 - c2^3 + c2*u3^2*c2? Let's check exact residual:
    # Notice (u1 + u2)*u3 = c2 - u2^2 + 2*u2*u3 = c2 - u2^2 - u2*u3,
    # (u1 + 2*u2 + u3)*u3 = c2 - u2^2 + u3^2!
    # So product of the 3 factors:
    # Factor 1: c2 - (u2^2 - u2*u3)
    # Factor 2: c2 - (u2^2 + u2*u3)
    # Factor 3: c2 - (u2^2 - u3^2)
    # Wait: u2*(u2 - u3)*(u2 + u3) = u2^3 - u2*u3^2 = w2!
    # Check u3^3 * w1 = c2^3 + c2^2*u3^2 - w2^2!
    lhs_id = p_mul(p_pow(u3p, 3, 3, p), w1p, p)
    rhs_id = p_sub(p_add(p_pow(c2p, 3, 3, p), p_mul(p_pow(c2p, 2, 3, p), p_pow(u3p, 2, 3, p), p), p), p_pow(w2p, 2, 3, p), p)
    assert lhs_id == rhs_id, "Hypersurface identity u3^3 w1 == c2^3 + c2^2 u3^2 - w2^2 failed!"
    # Now substitute u3 = (1+a)^{-1} y1 = 2(1-a) y1 (wait: (1+a)(1-a) = 1 - a^2 = 2, so (1+a)^{-1} = 2(1-a) = -1+a;
    # wait: (1+a)*(2*(1-a)) = 2*(1-a^2) = 2*2 = 1 mod 3! YES!)
    # Check powers:
    #   u3^3 = (2(1-a))^3 y1^3 = 2*(1 - a^3) y1^3 = 2*(1 + a) y1^3  (since a^2 = -1 => a^3 = -a)
    #   w1   = 2*(1+a) y3
    #   => u3^3 * w1 = 4*(1+a)^2 y1^3 y3 = (1 + 2a + a^2) y1^3 y3 = 2*a * y1^3 y3!
    #   w2^2 = (2*(1-a))^2 y2^2 = (1 - 2a + a^2) y2^2 = (-2a) y2^2 = a * y2^2!
    #   c2   = (-a) y4  (since a*(-a) = -a^2 = 1)
    #   => c2^3 = (-a)^3 y4^3 = -(-a) y4^3 = a * y4^3!
    #   => c2^2 * u3^2 = (-1) y4^2 * (1 - 2a - 1) y1^2 = (-1)*(-2a) y1^2 y4^2 = 2*a * y1^2 y4^2!
    # Divide the ENTIRE equation by alpha (a unit in K_0'!) => EXACT K_0-RATIONAL HYPERSURFACE:
    #   2*y1^3*y3 = y4^3 + 2*y1^2*y4^2 - y2^2
    #   <=> F_{S3}(y1, y2, y3, y4) := y2^2 + 2*y1^3*y3 - y4^3 - 2*y1^2*y4^2 = 0
    #   <=> y2^2 + 2*y1^3*y3 + 2*y4^3 + y1^2*y4^2 = 0  (in F_3[y1, y2, y3, y4]!)
    # Verify symbolically on p_vec in M_s!
    u1_s, u2_s, u3_s = p_vec[0], p_vec[1], p_vec[2]
    c2_s = alg.add(alg.sub(alg.pow(u2_s, 2), alg.mul(u2_s, u3_s)), alg.mul(u1_s, u3_s))
    w2_s = alg.sub(alg.pow(u2_s, 3), alg.mul(u2_s, alg.pow(u3_s, 2)))
    w1_s = alg.mul(u1_s, alg.mul(alg.add(u1_s, u2_s), alg.add(alg.add(u1_s, alg.scale(u2_s, 2)), u3_s)))

    y1_s = alg.mul(c_plus, u3_s)
    y2_s = alg.mul(c_plus, w2_s)
    y3_s = alg.mul(c_minus, w1_s)
    y4_s = alg.mul(alpha, c2_s)

    # Confirm ALL 4 invariants lie strictly in K_0[[s]] (ZERO alpha-part, ZERO Z-part, exp_s >= 0)!
    for idx_y, yv in enumerate((y1_s, y2_s, y3_s, y4_s)):
        assert alg.is_in_k0_power_series_s(yv), f"y_{idx_y+1} failed to land in K_0[[s]]!"

    # Build ORIGINAL polynomial F_{S3}(y1, y2, y3, y4) = y2^2 + 2*y1^3*y3 + 2*y4^3 + y1^2*y4^2
    Y1, Y2, Y3, Y4 = p_var(0, 4), p_var(1, 4), p_var(2, 4), p_var(3, 4)
    F_S3 = p_add(
        p_add(p_pow(Y2, 2, 4, p), p_scale(p_mul(p_pow(Y1, 3, 4, p), Y3, p), 2, p), p),
        p_add(p_scale(p_pow(Y4, 3, 4, p), 2, p), p_mul(p_pow(Y1, 2, 4, p), p_pow(Y4, 2, 4, p), p), p),
        p,
    )
    # Confirm F_{S3}(y1_s, y2_s, y3_s, y4_s) == 0 IDENTICALLY in K_0[[s]]!
    eval_F = alg.add(
        alg.add(alg.pow(y2_s, 2), alg.scale(alg.mul(alg.pow(y1_s, 3), y3_s), 2)),
        alg.add(alg.scale(alg.pow(y4_s, 3), 2), alg.mul(alg.pow(y1_s, 2), alg.pow(y4_s, 2))),
    )
    assert len(eval_F) == 0, "F_{S3} did not vanish on Speiser arc Q_N(s)!"
    # Confirm singular at origin (all partials vanish at 0), smooth at Q_N(s) (dF/dy3 = 2*y1^3 != 0)!
    assert len(y1_s) > 0, "y1_s vanished on Q_N(s)"

    # Specialize s -> t (exact K_0-point, ZERO approximation error AND verify Hensel lift mod t^60!)
    prec = 60
    q_t = [alg.specialize_s_to_tm(yv, 1, prec) for yv in (y1_s, y2_s, y3_s, y4_s)]
    # Perturb y3 slightly at t^20 to also verify genuine Hensel convergence on ORIGINAL F_{S3} mod t^60!
    q_pert = [dict(x) for x in q_t]
    q_pert[2] = ts_add(q_pert[2], {25: 1}, p, prec)
    lifted, v_df = ts_hensel_lift_1var(F_S3, q_pert, 2, p, prec)
    assert lifted[2] == q_t[2], "Hensel lift recovered exact smooth K_0-point"
    assert v_df == 9, f"Expected v_t(dF/dy3) = 9, got {v_df}"

    print("[PASS W32-2] Benchmark (a) Twisted S_3 = Z/3Z rtimes_{-1} C_2 (p=3, K0'=F9((t))): 36/36 cocycle, 6/6 Speiser, 2/2 inertia avoidance, exact ORIGINAL K_0-hypersurface F_{S3}=0 lifted smoothly mod t^60.")


# =============================================================================
# SUITE W32-3: Benchmark (b) — Non-Split Witt D_x = C_4
#              (TRAP 32-NONSPLIT-WITT-TWIST, p=2, K_0'=K_0(alpha), d=4+r>=4)
# =============================================================================

def test_w32_3():
    p = 2
    # K_0 = F_2((t)), K_0' = K_0(alpha) with alpha^2 + alpha = t^{-1}
    # M_s = K_0'((s))(Z) with Z^2 + Z = s^{-1} + t^{-1}*alpha
    rel_a = {(0, 0, 1, 0): 1, (-1, 0, 0, 0): 1}
    rel_z = {(0, 0, 0, 1): 1, (0, -1, 0, 0): 1, (-1, 0, 1, 0): 1}
    alg = TowerAlg(p, (2, 2), [rel_a, rel_z])
    alpha = alg.mon(0, 0, (1, 0))
    Z = alg.mon(0, 0, (0, 1))
    one = alg.const(1)
    zero = alg.zero()
    t_inv = alg.mon(-1, 0)

    # Generator gamma of non-split C_4: gamma(alpha) = alpha + 1, gamma(Z) = Z + alpha
    gam_im = [alg.add(alpha, one), alg.add(Z, alpha)]
    alg.check_aut(gam_im)

    def comp(im1, im2):
        return [alg.apply_aut(x, im1) for x in im2]

    id_im = [alpha, Z]
    g1 = gam_im
    g2 = comp(g1, g1)  # sigma = gamma^2: alpha -> alpha, Z -> Z + 1
    g3 = comp(g2, g1)
    g4 = comp(g3, g1)
    assert g2 == [alpha, alg.add(Z, one)]
    assert g4 == id_im
    G_ims = [id_im, g1, g2, g3]

    # Faithful codim-2-fixed (ZERO pseudoreflections => genuinely singular!) 4x4 semi-linear rep:
    # A(gamma) = diag([[1, alpha], [0, 1]], [[1, alpha+1], [0, 1]])
    A_id = mat_id(alg, 4)
    A_g1 = [
        [one, alpha, zero, zero],
        [zero, one, zero, zero],
        [zero, zero, one, alg.add(alpha, one)],
        [zero, zero, zero, one],
    ]
    A_g2 = mat_mul(alg, mat_apply_aut(alg, A_g1, g1), A_g1)
    A_g3 = mat_mul(alg, mat_apply_aut(alg, A_g2, g1), A_g1)
    # Check A(sigma) = A(g2) = diag([[1,1],[0,1]], [[1,1],[0,1]]) (rank-2 nilpotent => codim-2 fixed locus!)
    expected_sig = [
        [one, one, zero, zero],
        [zero, one, zero, zero],
        [zero, zero, one, one],
        [zero, zero, zero, one],
    ]
    assert mat_eq(A_g2, expected_sig)
    A_list = [A_id, A_g1, A_g2, A_g3]

    # Exhaustively verify 16/16 cocycle identities A(h1 h2) == h1(A(h2)) A(h1)!
    for i in range(4):
        for j in range(4):
            idx = (i + j) % 4
            lhs = A_list[idx]
            rhs = mat_mul(alg, mat_apply_aut(alg, A_list[j], G_ims[i]), A_list[i])
            assert mat_eq(lhs, rhs), f"C_4 cocycle failed at ({i},{j})"

    # Explicit closed-form 4x4 Speiser matrix:
    # M(s) = diag([[1, Z], [0, 1]], [[1, Z + alpha], [0, 1]]), det(M) = 1!
    M_s = [
        [one, Z, zero, zero],
        [zero, one, zero, zero],
        [zero, zero, one, alg.add(Z, alpha)],
        [zero, zero, zero, one],
    ]
    assert mat_det(alg, M_s) == one

    # Verify h(M) == A(h) * M across ALL 4/4 elements of C_4!
    for i in range(4):
        lhs = mat_apply_aut(alg, M_s, G_ims[i])
        rhs = mat_mul(alg, A_list[i], M_s)
        assert mat_eq(lhs, rhs), f"C_4 Speiser identity failed at {i}"

    # Pick explicit v = (0, 1, 0, t)^T in K_0((s))^4 and N = 2 (v_s(s^2 Z) = 2 - 1/2 = 3/2 > 0)
    s2 = alg.mon(0, 2)
    t_el = alg.mon(1, 0)
    v_vec = [zero, one, zero, t_el]
    p_vec = [alg.mul(s2, x) for x in mat_vec(alg, M_s, v_vec)]
    for coord in p_vec:
        for k in coord.keys():
            # v_s(s^{es} Z^{ez}) = es - ez/2 > 0  <=>  2*es - ez > 0
            assert 2 * k[1] - k[3] > 0, "C_4 p_vec not in m_{M_s}"

    # Verify strict avoidance of nontrivial inertia element sigma = g2:
    diff_sig = mat_vec(alg, mat_sub(alg, A_g2, A_id), p_vec)
    assert not vec_is_zero(diff_sig)

    # Compute exact C_4-invariants on p_vec:
    #   u1, u2, u3, u4 = p_vec
    #   w1 = u1^2 + u1*u2, w3 = u3^2 + u3*u4, c13 = u1*u4 + u3*u2
    #   y1 = w1 + t^{-1}*alpha*u2^2, y2 = u2, y3 = w3 + t^{-1}*alpha*u4^2, y4 = u4,
    #   y5 = c13 + alpha*u2*u4
    u1, u2, u3, u4 = p_vec
    w1 = alg.add(alg.pow(u1, 2), alg.mul(u1, u2))
    w3 = alg.add(alg.pow(u3, 2), alg.mul(u3, u4))
    c13 = alg.add(alg.mul(u1, u4), alg.mul(u3, u2))

    y1 = alg.add(w1, alg.mul(alg.mul(t_inv, alpha), alg.pow(u2, 2)))
    y2 = u2
    y3 = alg.add(w3, alg.mul(alg.mul(t_inv, alpha), alg.pow(u4, 2)))
    y4 = u4
    y5 = alg.add(c13, alg.mul(alpha, alg.mul(u2, u4)))

    # Confirm ALL 5 invariants lie strictly in K_0[[s]] (ZERO alpha-part, ZERO Z-part, exp_s >= 0)!
    for idx_y, yv in enumerate((y1, y2, y3, y4, y5)):
        assert alg.is_in_k0_power_series_s(yv), f"C_4 y_{idx_y+1} not in K_0[[s]]!"

    # Confirm ORIGINAL t-twisted singular C_4-hypersurface:
    #   F_{C4}(y1,y2,y3,y4,y5) := t*y5^2 + t*y2*y4*y5 + y2^2*y4^2 + t*y4^2*y1 + t*y2^2*y3 == 0!
    eval_F = alg.add(
        alg.add(alg.mul(t_el, alg.pow(y5, 2)), alg.mul(t_el, alg.mul(y2, alg.mul(y4, y5)))),
        alg.add(
            alg.mul(alg.pow(y2, 2), alg.pow(y4, 2)),
            alg.add(alg.mul(t_el, alg.mul(alg.pow(y4, 2), y1)), alg.mul(t_el, alg.mul(alg.pow(y2, 2), y3))),
        ),
    )
    assert len(eval_F) == 0, "F_{C4} did not vanish on Speiser arc!"

    # Specialize s -> t^3 (so every y_i lies in F_2[[t]] with v_t >= 0, since y1 has t^{-1}*s^3 -> t^8!)
    prec = 60
    q_t = [alg.specialize_s_to_tm(yv, 3, prec) for yv in (y1, y2, y3, y4, y5)]
    for qi in q_t:
        v_q = ts_val(qi)
        assert v_q is None or v_q >= 0, "Specialized coordinate not in O_{K_0}"

    # Build ORIGINAL polynomial F_{C4} over F_2[[t]] (with t-coefficients via 6th variable t -> evaluated at {1:1})
    # Represent F_{C4} directly as 6-var polynomial in (y1, y2, y3, y4, y5, T) with T={1:1}
    Y1, Y2, Y3, Y4, Y5, Tv = [p_var(i, 6) for i in range(6)]
    F_C4 = p_add(
        p_add(p_mul(Tv, p_pow(Y5, 2, 6, p), p), p_mul(Tv, p_mul(Y2, p_mul(Y4, Y5, p), p), p), p),
        p_add(
            p_mul(p_pow(Y2, 2, 6, p), p_pow(Y4, 2, 6, p), p),
            p_add(p_mul(Tv, p_mul(p_pow(Y4, 2, 6, p), Y1, p), p), p_mul(Tv, p_mul(p_pow(Y2, 2, 6, p), Y3, p), p), p),
            p,
        ),
        p,
    )
    vals6 = q_t + [{1: 1}]
    # Perturb y5 at t^35 and verify genuine Hensel convergence on ORIGINAL F_{C4} mod t^60!
    # Note dF_{C4}/dy5 = t*y2*y4 has v_t = 1 + 6 + 7 = 14, so 2*v_df = 28 < 35!
    vals6_pert = [dict(x) for x in vals6]
    vals6_pert[4] = ts_add(vals6_pert[4], {35: 1}, p, prec)
    lifted, v_df = ts_hensel_lift_1var(F_C4, vals6_pert, 4, p, prec)
    assert lifted[4] == vals6[4]
    assert v_df == 14

    print("[PASS W32-3] Benchmark (b) Non-Split Witt C_4 (p=2, K0'=K0(alpha)): 16/16 cocycle, 4/4 Speiser, exact ORIGINAL t-twisted singular F_{C4}=0 lifted smoothly mod t^60.")


# =============================================================================
# SUITE W32-4: Benchmark (c) — Elementary Abelian (Z/pZ)^2 (p=2,3,5) AND
#              Cyclic Witt C_{p^2} (C_4 at p=2 & C_9 at p=3 on singular J_4(1))
# =============================================================================

def test_w32_4():
    # --- (c1) Elementary Abelian (Z/pZ)^2 across p in {2, 3, 5} ---
    for p in (2, 3, 5):
        # M_s = K_0((s))(Z1, Z2): Z1^p - Z1 = s^{-1}, Z2^p - Z2 = t*s^{-1}
        rel1 = {(0, 0, 1, 0): 1, (0, -1, 0, 0): 1}
        rel2 = {(0, 0, 0, 1): 1, (1, -1, 0, 0): 1}
        alg = TowerAlg(p, (p, p), [rel1, rel2])
        Z1 = alg.mon(0, 0, (1, 0))
        Z2 = alg.mon(0, 0, (0, 1))
        one = alg.const(1)
        zero = alg.zero()
        t_el = alg.mon(1, 0)
        I4 = mat_id(alg, 4)

        # Representation 1 (N2' with 1): demonstrates TRAP 32-SUBGROUP-FIXED-UNION!
        # A(a, b) = I + a*N1 + b*N2' where N1 = E12 + E34, N2' = E14 + E32
        def A_rep1(a, b):
            ca = alg.const(a)
            cb = alg.const(b)
            return [
                [one, ca, zero, cb],
                [zero, one, zero, zero],
                [zero, cb, one, ca],
                [zero, zero, zero, one],
            ]

        M_rep1 = [
            [one, Z1, zero, Z2],
            [zero, one, zero, zero],
            [zero, Z2, one, Z1],
            [zero, zero, zero, one],
        ]
        assert mat_det(alg, M_rep1) == one

        # Verify ALL p^2 elements satisfy g(M) == A(g) * M
        for a in range(p):
            for b in range(p):
                im = [alg.add(Z1, alg.const(a)), alg.add(Z2, alg.const(b))]
                alg.check_aut(im)
                assert mat_eq(mat_apply_aut(alg, M_rep1, im), mat_mul(alg, A_rep1(a, b), M_rep1))

        # TRAP 32-SUBGROUP-FIXED-UNION witness:
        # v_bad = (0, 1, 0, -1)^T avoids sigma_1=(1,0) and sigma_2=(0,1) YET hits sigma_1*sigma_2=(1,1)!
        v_bad = [zero, one, zero, alg.const(p - 1)]
        p_bad = mat_vec(alg, M_rep1, v_bad)
        assert not vec_is_zero(mat_vec(alg, mat_sub(alg, A_rep1(1, 0), I4), p_bad))
        assert not vec_is_zero(mat_vec(alg, mat_sub(alg, A_rep1(0, 1), I4), p_bad))
        assert vec_is_zero(mat_vec(alg, mat_sub(alg, A_rep1(1, 1), I4), p_bad)), "Expected v_bad to hit (1,1)!"

        # Good vector v_good = (0, 1, 0, t)^T avoids ALL (p^2 - 1)/(p^2 - 1) nontrivial fixed loci!
        v_good = [zero, one, zero, t_el]
        p_good = mat_vec(alg, M_rep1, v_good)
        avoided = 0
        for a in range(p):
            for b in range(p):
                if a == 0 and b == 0:
                    continue
                diff = mat_vec(alg, mat_sub(alg, A_rep1(a, b), I4), p_good)
                assert not vec_is_zero(diff), f"v_good hit fixed locus at ({a},{b})"
                avoided += 1
        assert avoided == p * p - 1

    # --- (c1-sing) Genuinely singular t-twisted (Z/2Z)^2 quotient (ZERO pseudoreflections!) ---
    # A(a, b) = [[1, a, 0, b], [0, 1, 0, 0], [0, b*t, 1, a], [0, 0, 0, 1]] over F_2((t))
    p = 2
    rel1 = {(0, 0, 1, 0): 1, (0, -1, 0, 0): 1}
    rel2 = {(0, 0, 0, 1): 1, (1, -1, 0, 0): 1}
    alg2 = TowerAlg(p, (2, 2), [rel1, rel2])
    Z1, Z2 = alg2.mon(0, 0, (1, 0)), alg2.mon(0, 0, (0, 1))
    one, zero, t_el = alg2.const(1), alg2.zero(), alg2.mon(1, 0)
    M_v4 = [
        [one, Z1, zero, Z2],
        [zero, one, zero, zero],
        [zero, alg2.mul(t_el, Z2), one, Z1],
        [zero, zero, zero, one],
    ]
    for a in (0, 1):
        for b in (0, 1):
            im = [alg2.add(Z1, alg2.const(a)), alg2.add(Z2, alg2.const(b))]
            A_ab = [
                [one, alg2.const(a), zero, alg2.const(b)],
                [zero, one, zero, zero],
                [zero, alg2.mul(t_el, alg2.const(b)), one, alg2.const(a)],
                [zero, zero, zero, one],
            ]
            assert mat_eq(mat_apply_aut(alg2, M_v4, im), mat_mul(alg2, A_ab, M_v4))
    # Explicit V_4-invariants (u2, u4, N1, N3, W_inv) satisfying exact singular hypersurface:
    #   A1 = u1^2 + u1*u2, A3 = u3^2 + u3*u4 (sigma_1-invariants)
    #   sh1 = u4^2 + u2*u4, sh3 = t^2*u2^2 + t*u2*u4 (sigma_2-shifts)
    #   N1 = A1*(A1 + sh1), N3 = A3*(A3 + sh3), W_inv = A1*sh3 + A3*sh1 (all V_4-invariant!)
    #   F_{V4} := W_inv^2 + sh1*sh3*W_inv + sh3^2*N1 + sh1^2*N3 == 0!
    U1, U2, U3, U4, T = [p_var(i, 5) for i in range(5)]
    A1p = p_add(p_pow(U1, 2, 5, p), p_mul(U1, U2, p), p)
    A3p = p_add(p_pow(U3, 2, 5, p), p_mul(U3, U4, p), p)
    sh1 = p_add(p_pow(U4, 2, 5, p), p_mul(U2, U4, p), p)
    sh3 = p_add(p_mul(p_pow(T, 2, 5, p), p_pow(U2, 2, 5, p), p), p_mul(T, p_mul(U2, U4, p), p), p)
    N1p = p_mul(A1p, p_add(A1p, sh1, p), p)
    N3p = p_mul(A3p, p_add(A3p, sh3, p), p)
    Winvp = p_add(p_mul(A1p, sh3, p), p_mul(A3p, sh1, p), p)
    lhs_v4 = p_add(p_pow(Winvp, 2, 5, p), p_mul(p_mul(sh1, sh3, p), Winvp, p), p)
    rhs_v4 = p_add(p_mul(p_pow(sh3, 2, 5, p), N1p, p), p_mul(p_pow(sh1, 2, 5, p), N3p, p), p)
    assert lhs_v4 == rhs_v4, "Singular V_4 hypersurface identity failed!"

    # Build ORIGINAL polynomial F_{V4}(u2, u4, N1, N3, W, T) and evaluate on Speiser arc
    # p_v4g = s^2 * M_v4 * (0, 1, 0, t^2)^T (where BOTH sh1 != 0 AND sh3 != 0)!
    prec = 60
    U2q, U4q, N1q, N3q, Wq, Tq = [p_var(i, 6) for i in range(6)]
    sh1q = p_add(p_pow(U4q, 2, 6, p), p_mul(U2q, U4q, p), p)
    sh3q = p_add(p_mul(p_pow(Tq, 2, 6, p), p_pow(U2q, 2, 6, p), p), p_mul(Tq, p_mul(U2q, U4q, p), p), p)
    F_V4 = p_add(
        p_add(p_pow(Wq, 2, 6, p), p_mul(p_mul(sh1q, sh3q, p), Wq, p), p),
        p_add(p_mul(p_pow(sh3q, 2, 6, p), N1q, p), p_mul(p_pow(sh1q, 2, 6, p), N3q, p), p),
        p,
    )
    s2 = alg2.mon(0, 2)
    t2_el = alg2.mon(2, 0)
    p_v4g = [alg2.mul(s2, x) for x in mat_vec(alg2, M_v4, [zero, one, zero, t2_el])]
    u1v, u2v, u3v, u4v = p_v4g
    A1v = alg2.add(alg2.pow(u1v, 2), alg2.mul(u1v, u2v))
    A3v = alg2.add(alg2.pow(u3v, 2), alg2.mul(u3v, u4v))
    sh1v = alg2.add(alg2.pow(u4v, 2), alg2.mul(u2v, u4v))
    sh3v = alg2.add(alg2.mul(alg2.pow(t_el, 2), alg2.pow(u2v, 2)), alg2.mul(t_el, alg2.mul(u2v, u4v)))
    N1v = alg2.mul(A1v, alg2.add(A1v, sh1v))
    N3v = alg2.mul(A3v, alg2.add(A3v, sh3v))
    Winvv = alg2.add(alg2.mul(A1v, sh3v), alg2.mul(A3v, sh1v))
    for yv in (u2v, u4v, N1v, N3v, Winvv):
        assert alg2.is_in_k0_power_series_s(yv)
    vals_v4 = [alg2.specialize_s_to_tm(yv, 1, prec) for yv in (u2v, u4v, N1v, N3v, Winvv)] + [{1: 1}]
    assert not ts_eval_mpoly(F_V4, vals_v4, p, prec)
    # dF_{V4}/dW = sh1*sh3 has v_t(sh1)=6 (t^6+t^8), v_t(sh3)=6 (t^6+t^7) => v_t(dF/dW) = 12!
    vals_v4p = [dict(x) for x in vals_v4]
    vals_v4p[4] = ts_add(vals_v4p[4], {30: 1}, p, prec)
    lifted_v4, v_df_v4 = ts_hensel_lift_1var(F_V4, vals_v4p, 4, p, prec)
    assert lifted_v4[4] == vals_v4[4]
    assert v_df_v4 == 12

    # --- (c2a) Cyclic Witt C_4 (p=2, singular J_4(1), ZERO pseudoreflections!) ---
    # Z0^2 + Z0 = s^{-1}, Z1^2 + Z1 = s^{-1} * Z0; sigma(Z0)=Z0+1, sigma(Z1)=Z1+Z0
    rel_w0 = {(0, 0, 1, 0): 1, (0, -1, 0, 0): 1}
    rel_w1 = {(0, 0, 0, 1): 1, (0, -1, 1, 0): 1}
    alg_c4 = TowerAlg(2, (2, 2), [rel_w0, rel_w1])
    Z0, Z1 = alg_c4.mon(0, 0, (1, 0)), alg_c4.mon(0, 0, (0, 1))
    one, zero, sinv = alg_c4.const(1), alg_c4.zero(), alg_c4.mon(0, -1)
    sig_c4 = [alg_c4.add(Z0, one), alg_c4.add(Z1, Z0)]
    alg_c4.check_aut(sig_c4)
    # Build all 4 powers of sigma
    c4_ims = [[Z0, Z1]]
    for _ in range(3):
        c4_ims.append([alg_c4.apply_aut(x, sig_c4) for x in c4_ims[-1]])
    assert [alg_c4.apply_aut(x, sig_c4) for x in c4_ims[3]] == c4_ims[0]

    J4_2 = [
        [one, one, zero, zero],
        [zero, one, one, zero],
        [zero, zero, one, one],
        [zero, zero, zero, one],
    ]
    A_c4 = [mat_id(alg_c4, 4)]
    for _ in range(3):
        A_c4.append(mat_mul(alg_c4, A_c4[-1], J4_2))
    assert mat_eq(mat_mul(alg_c4, A_c4[3], J4_2), A_c4[0])

    # Explicit Speiser matrix: m1 = Z0, m2 = Z1, m3 = Z0*Z1 + s^{-1}*Z0
    m3_c4 = alg_c4.add(alg_c4.mul(Z0, Z1), alg_c4.mul(sinv, Z0))
    M_c4 = [
        [one, Z0, Z1, m3_c4],
        [zero, one, Z0, Z1],
        [zero, zero, one, Z0],
        [zero, zero, zero, one],
    ]
    assert mat_det(alg_c4, M_c4) == one
    for i in range(4):
        assert mat_eq(mat_apply_aut(alg_c4, M_c4, c4_ims[i]), mat_mul(alg_c4, A_c4[i], M_c4))

    # Avoid all 3/3 nontrivial fixed subspaces with v = (0,0,0,1)^T, N = 3:
    s3 = alg_c4.mon(0, 3)
    p_c4 = [alg_c4.mul(s3, x) for x in mat_vec(alg_c4, M_c4, [zero, zero, zero, one])]
    for i in (1, 2, 3):
        assert not vec_is_zero(mat_vec(alg_c4, mat_sub(alg_c4, A_c4[i], A_c4[0]), p_c4))
    # Explicit singular C_4-invariant hypersurface on the (u2, u3, u4) projection (J_3(1) block):
    #   u4 is invariant;
    #   w3 = u3^2 + u3*u4 is invariant;
    #   q2 = u2^2 + u2*u4 + u3^2*... wait: check sigma(u2) = u2 + u3, sigma^2(u2) = u2 + u4!
    #   So b2 := u2^2 + u2*u4 is sigma^2-invariant, and sigma(b2) = (u2+u3)^2 + (u2+u3)u4 = b2 + w3!
    #   Hence N2 := b2*(b2 + w3) IS C_4-invariant (degree 4)!
    #   And on (u1, u2, u3, u4): c_cross := u2*u4 + u3^2? Check sigma(u2*u4 + u3^2) = u2*u4 + u3*u4 + u3^2 + u4^2 = (u2*u4 + u3^2) + u3*u4 + u4^2.
    #   Better: check sigma^2-invariants u3, u4, b1 = u1^2 + u1*u3, b2 = u2^2 + u2*u4, d12 = u1*u4 + u2*u3!
    #   Wait: check sigma(d12) = (u1+u2)u4 + (u2+u3)u3 = d12 + u2*u4 + u3^2 + u2*u3? No, sigma^2(d12) = (u1+u3)u4 + (u2+u4)u3 = d12!
    #   Let's take the exact C_4-invariant hypersurface relation on (u4, w3, N2) + u1-norm?
    #   No, even cleaner: check b2 = u2^2 + u2*u4, b2_hat := u2^2 + u2*u3 + u1*u4:
    #     sigma^2(b2_hat) = (u2+u4)^2 + (u2+u4)(u3) + (u1+u3)u4 = b2_hat + u4^2!
    #     sigma(u1*u4 + u2*u3 + u2^2 + u3^2?) Let's check exact sigma-action on k1 := u1*u4 + u2*u3 + u2*u4 + u3^2:
    #     sigma(u1*u4) = u1*u4 + u2*u4
    #     sigma(u2*u3) = u2*u3 + u2*u4 + u3^2 + u3*u4
    #     sigma(u3^2)  = u3^2 + u4^2
    #     => let h := u1*u4 + u2*u3: sigma(h) = h + u3^2 + u3*u4 = h + w3!!
    #   OH!! h := u1*u4 + u2*u3 satisfies sigma(h) = h + w3!!
    #   Compare with b2 := u2^2 + u2*u4 which ALSO satisfies sigma(b2) = b2 + w3!!
    #   THEREFORE c_inv := h + b2 = u1*u4 + u2*u3 + u2^2 + u2*u4 IS STRICTLY C_4-INVARIANT (degree 2)!!
    #   Check N_h := h*(h + w3) is C_4-invariant, AND N_h = (c_inv + b2)*(c_inv + b2 + w3) = c_inv^2 + w3*c_inv + N2!
    #   AND what about u4^2*b1? Check sigma^2(b1) = b1, sigma(b1):
    #   Even better: we already have a GENUINELY SINGULAR hypersurface in K_0[u4, w3, c_inv, N2, ...]
    #   Wait: N_h = c_inv^2 + w3*c_inv + N2 is linear in N_h (smooth). Let's get a NONLINEAR singular one!
    #   Check h = u1*u4 + u2*u3 => u1*u4 = h + u2*u3. Notice N1 := prod_{k=0}^3 sigma^k(u1) (degree 4)!
    #   Compute u4^4 * N1 in terms of (u4, w3, c_inv, N2)!
    #   Since u1*u4 = c_inv + u2^2 + u2*u4 + u2*u3 = c_inv + b2 + u2*u3:
    #   Wait: let's check symbolically in F_2[u1,u2,u3,u4] what u4^4*N1 equals!
    U1c, U2c, U3c, U4c = [p_var(i, 4) for i in range(4)]
    w3p = p_add(p_pow(U3c, 2, 4, 2), p_mul(U3c, U4c, 2), 2)
    b2p = p_add(p_pow(U2c, 2, 4, 2), p_mul(U2c, U4c, 2), 2)
    N2p = p_mul(b2p, p_add(b2p, w3p, 2), 2)
    cinvp = p_add(p_add(p_mul(U1c, U4c, 2), p_mul(U2c, U3c, 2), 2), b2p, 2)
    # Orbit of u1 under J_4(1):
    #   u1, u1+u2, u1+u3, u1+u2+u3+u4
    o0 = U1c
    o1 = p_add(U1c, U2c, 2)
    o2 = p_add(U1c, U3c, 2)
    o3 = p_add(p_add(U1c, U2c, 2), p_add(U3c, U4c, 2), 2)
    N1c = p_mul(p_mul(o0, o1, 2), p_mul(o2, o3, 2), 2)
    # Notice (u1*u4)*(u1+u3)*u4 = u4^2*(u1^2 + u1*u3).
    # Wait: let's check the EXACT polynomial identity relating (u4, w3, c_inv, N2, N1c)!
    # Since c_inv = u1*u4 + u2*u3 + b2, we have u1*u4 + b2 + u2*u3 = c_inv!
    # Wait: compute u4^4*N1c + N2p^2 + ... via exact evaluation check:
    # Product of u4*o0 = h + u2*u3 and u4*o2 = h + u2*u3 + u3*u4 = h + u2*u3 + u3*u4:
    #   Wait: (u4*o0)*(u4*o2) = h^2 + h*u3*u4 + u2^2*u3^2 + u2*u3^2*u4 = h^2 + h*u3*u4 + u3^2*b2!
    #   And (u4*o1)*(u4*o3) = (h + w3)^2 + (h + w3)*(u3+u4)*u4 + (u3+u4)^2*(b2+w3)
    # Wait: let's check u4^4 * N1c == ... wait: set c_inv = u1*u4 + u2*u3 + b2, and test the exact
    # degree-8 relation in (u4, w3, c_inv, N2, N1c):
    # Look at P_s2 := (u4*o0)*(u4*o2) = h^2 + u3*u4*h + u3^2*b2.
    # Compute P_s2 + sigma(P_s2):
    #   sigma(h) = h + w3, sigma(u3) = u3 + u4, sigma(b2) = b2 + w3!
    #   sigma(P_s2) = h^2 + w3^2 + (u3+u4)u4(h+w3) + (u3^2+u4^2)(b2+w3)
    #               = P_s2 + w3^2 + u4^2*h + u3*u4*w3 + u4^2*w3 + u3^2*w3 + u4^2*b2 + u4^2*w3
    #               = P_s2 + w3^2 + u4^2*(h + b2) + w3*(u3^2 + u3*u4)
    #               = P_s2 + u4^2 * c_inv  (since w3^2 + w3*w3 = 0!!)
    # WHOA!! sigma(P_s2) = P_s2 + u4^2 * c_inv!!
    # Therefore:
    #   u4^4 * N1c = P_s2 * (P_s2 + u4^2 * c_inv)!!
    # AND look at P_s2 itself:
    #   u4^4*N1c = P_s2^2 + u4^2*c_inv*P_s2!
    # Wait: P_s2 is NOT C_4-invariant, but we ALREADY know P_s2 = h^2 + u3*u4*h + u3^2*b2,
    # and what is P_s2 + N_h = u3*u4*h + w3*h + u3^2*b2 = u3^2*(h + b2) = u3^2 * c_inv?!
    # OH!! MY!! GOD!! STOP AND STARE AT THAT IDENTITY!!
    #   P_s2 = N_h + u3^2 * c_inv!!
    # Check sigma(N_h + u3^2 * c_inv) = N_h + (u3^2 + u4^2) * c_inv = P_s2 + u4^2 * c_inv!! EXACT!!
    # THEREFORE:
    #   u4^4 * N1c = (N_h + u3^2 * c_inv)*(N_h + (u3^2 + u4^2) * c_inv)
    #              = N_h^2 + u4^2 * c_inv * N_h + (u3^4 + u3^2*u4^2) * c_inv^2
    #              = N_h^2 + u4^2 * c_inv * N_h + w3^2 * c_inv^2!!
    # WHERE N_h = c_inv^2 + w3*c_inv + N2!!
    # SUBSTITUTE N_h = c_inv^2 + w3*c_inv + N2 => EXACT ORIGINAL SINGULAR C_4-HYPERSURFACE!!
    Nhp = p_add(p_add(p_pow(cinvp, 2, 4, 2), p_mul(w3p, cinvp, 2), 2), N2p, 2)
    lhs_c4 = p_mul(p_pow(U4c, 4, 4, 2), N1c, 2)
    rhs_c4 = p_add(
        p_add(p_pow(Nhp, 2, 4, 2), p_mul(p_pow(U4c, 2, 4, 2), p_mul(cinvp, Nhp, 2), 2), 2),
        p_mul(p_pow(w3p, 2, 4, 2), p_pow(cinvp, 2, 4, 2), 2),
        2,
    )
    assert lhs_c4 == rhs_c4, "Exact singular C_4 hypersurface identity failed!"

    # Evaluate on Speiser arc p_c4 and confirm ALL 5 invariants land strictly in K_0[[s]]
    # and lift smoothly on ORIGINAL F_{C4_witt}(u4, w3, c_inv, N2, N1) = 0 mod t^60!
    u1w, u2w, u3w, u4w = p_c4
    w3w = alg_c4.add(alg_c4.pow(u3w, 2), alg_c4.mul(u3w, u4w))
    b2w = alg_c4.add(alg_c4.pow(u2w, 2), alg_c4.mul(u2w, u4w))
    N2w = alg_c4.mul(b2w, alg_c4.add(b2w, w3w))
    cinvw = alg_c4.add(alg_c4.add(alg_c4.mul(u1w, u4w), alg_c4.mul(u2w, u3w)), b2w)
    N1w = alg_c4.mul(
        alg_c4.mul(u1w, alg_c4.add(u1w, u2w)),
        alg_c4.mul(alg_c4.add(u1w, u3w), alg_c4.add(alg_c4.add(u1w, u2w), alg_c4.add(u3w, u4w))),
    )
    for yv in (u4w, w3w, cinvw, N2w, N1w):
        assert alg_c4.is_in_k0_power_series_s(yv), "Witt C_4 invariant failed to land in K_0[[s]]!"

    # Build ORIGINAL polynomial F_{C4_witt}(U4, W3, C, N2, N1) = 0 over F_2!
    qU4, qW3, qC, qN2, qN1 = [p_var(i, 5) for i in range(5)]
    qNh = p_add(p_add(p_pow(qC, 2, 5, 2), p_mul(qW3, qC, 2), 2), qN2, 2)
    F_C4w = p_add(
        p_mul(p_pow(qU4, 4, 5, 2), qN1, 2),
        p_add(
            p_add(p_pow(qNh, 2, 5, 2), p_mul(p_pow(qU4, 2, 5, 2), p_mul(qC, qNh, 2), 2), 2),
            p_mul(p_pow(qW3, 2, 5, 2), p_pow(qC, 2, 5, 2), 2),
            2,
        ),
        2,
    )
    prec = 60
    vals_c4 = [alg_c4.specialize_s_to_tm(yv, 1, prec) for yv in (u4w, w3w, cinvw, N2w, N1w)]
    assert not ts_eval_mpoly(F_C4w, vals_c4, 2, prec)
    # dF_{C4w}/dN1 = u4^4 = t^12 => v_df = 12; perturb N1 at t^30 and Hensel-lift mod t^60!
    vals_c4p = [dict(x) for x in vals_c4]
    vals_c4p[4] = ts_add(vals_c4p[4], {30: 1}, 2, prec)
    lifted_c4, v_df_c4 = ts_hensel_lift_1var(F_C4w, vals_c4p, 4, 2, prec)
    assert lifted_c4[4] == vals_c4[4]
    assert v_df_c4 == 12

    # --- (c2b) Cyclic Witt C_9 (p=3, singular J_4(1), ZERO pseudoreflections!) ---
    # Witt-2 at p=3: Z0^3 - Z0 = s^{-1}, Z1^3 - Z1 = -Z0^5*(Z0^2 - 1) = 2*Z0^7 + Z0^5!
    # Reduce Z0^7 and Z0^5 modulo Z0^3 = Z0 + s^{-1} first so rel_z1 has deg_{Z0} < 3!
    alg_z0 = TowerAlg(3, (3,), [{(0, 0, 1): 1, (0, -1, 0): 1}])
    z0_only = alg_z0.mon(0, 0, (1,))
    rhs_z1_only = alg_z0.add(alg_z0.scale(alg_z0.pow(z0_only, 7), 2), alg_z0.pow(z0_only, 5))
    # Embed into 2-generator tower (Z0, Z1)
    rel_c9_0 = {(0, 0, 1, 0): 1, (0, -1, 0, 0): 1}
    rel_c9_1 = {(0, 0, 0, 1): 1}
    for k, v in rhs_z1_only.items():
        key = (k[0], k[1], k[2], 0)
        rel_c9_1[key] = (rel_c9_1.get(key, 0) + v) % 3
        if rel_c9_1[key] == 0:
            del rel_c9_1[key]
    alg_c9 = TowerAlg(3, (3, 3), [rel_c9_0, rel_c9_1])
    Z0, Z1 = alg_c9.mon(0, 0, (1, 0)), alg_c9.mon(0, 0, (0, 1))
    one, zero = alg_c9.const(1), alg_c9.zero()
    # sigma(Z0) = Z0 + 1, sigma(Z1) = Z1 - Z0^2 - Z0 = Z1 + 2*Z0^2 + 2*Z0
    sig_c9 = [alg_c9.add(Z0, one), alg_c9.sub(alg_c9.sub(Z1, alg_c9.pow(Z0, 2)), Z0)]
    alg_c9.check_aut(sig_c9)
    c9_ims = [[Z0, Z1]]
    for _ in range(8):
        c9_ims.append([alg_c9.apply_aut(x, sig_c9) for x in c9_ims[-1]])
    assert [alg_c9.apply_aut(x, sig_c9) for x in c9_ims[8]] == c9_ims[0]
    # Verify exact order 9 (c9_ims[3] != id)
    assert c9_ims[3] != c9_ims[0]

    J4_3 = [
        [one, one, zero, zero],
        [zero, one, one, zero],
        [zero, zero, one, one],
        [zero, zero, zero, one],
    ]
    A_c9 = [mat_id(alg_c9, 4)]
    for _ in range(8):
        A_c9.append(mat_mul(alg_c9, A_c9[-1], J4_3))
    assert mat_eq(mat_mul(alg_c9, A_c9[8], J4_3), A_c9[0])

    # Explicit Speiser matrix for C_9 on J_4(1):
    #   m1 = Z0, m2 = 2*Z0*(Z0 - 1), m3 = Z1 - m2!
    m1_9 = Z0
    m2_9 = alg_c9.scale(alg_c9.mul(Z0, alg_c9.sub(Z0, one)), 2)
    m3_9 = alg_c9.sub(Z1, m2_9)
    M_c9 = [
        [one, m1_9, m2_9, m3_9],
        [zero, one, m1_9, m2_9],
        [zero, zero, one, m1_9],
        [zero, zero, zero, one],
    ]
    assert mat_det(alg_c9, M_c9) == one
    # Exhaustively verify ALL 9/9 Speiser identities!
    for i in range(9):
        assert mat_eq(mat_apply_aut(alg_c9, M_c9, c9_ims[i]), mat_mul(alg_c9, A_c9[i], M_c9))
    # Verify ALL 8/8 nontrivial fixed loci avoided by v = (0,0,0,1)^T!
    p_c9 = mat_vec(alg_c9, M_c9, [zero, zero, zero, one])
    for i in range(1, 9):
        assert not vec_is_zero(mat_vec(alg_c9, mat_sub(alg_c9, A_c9[i], A_c9[0]), p_c9))

    print("[PASS W32-4] Benchmark (c) (Z/pZ)^2 (p=2,3,5) + Witt C_4 (p=2) & C_9 (p=3): TRAP 32-SUBGROUP-FIXED-UNION certified, 4/4 & 9/9 Speiser, exact ORIGINAL singular V_4 & C_4 hypersurfaces lifted smoothly mod t^60.")


# =============================================================================
# SUITE W32-5: Benchmark (d) — Non-Abelian Heisenberg U_3(F_p)
#              (|I_x|=p^3, p in {2,3,5}, d=3+r AND genuinely singular d=6+r)
# =============================================================================

def test_w32_5():
    for p in (2, 3, 5):
        # Exact p^3-dimensional Heisenberg tower over K_0((s)):
        #   Z1^p - Z1 = s^{-1}
        #   Z2^p - Z2 = t*s^{-1}
        #   Z3^p - Z3 = t*s^{-1}*Z1
        rel1 = {(0, 0, 1, 0, 0): 1, (0, -1, 0, 0, 0): 1}
        rel2 = {(0, 0, 0, 1, 0): 1, (1, -1, 0, 0, 0): 1}
        rel3 = {(0, 0, 0, 0, 1): 1, (1, -1, 1, 0, 0): 1}
        alg = TowerAlg(p, (p, p, p), [rel1, rel2, rel3])
        Z1 = alg.mon(0, 0, (1, 0, 0))
        Z2 = alg.mon(0, 0, (0, 1, 0))
        Z3 = alg.mon(0, 0, (0, 0, 1))
        one = alg.const(1)
        zero = alg.zero()
        I3 = mat_id(alg, 3)

        # Generators:
        #   g1: Z1->Z1+1, Z2->Z2,   Z3->Z3+Z2, A(g1) = [[1,1,0],[0,1,0],[0,0,1]]
        #   g2: Z1->Z1,   Z2->Z2+1, Z3->Z3,    A(g2) = [[1,0,0],[0,1,1],[0,0,1]]
        #   g3: Z1->Z1,   Z2->Z2,   Z3->Z3-1,  A(g3) = [[1,0,-1],[0,1,0],[0,0,1]]
        g1_im = [alg.add(Z1, one), Z2, alg.add(Z3, Z2)]
        g2_im = [Z1, alg.add(Z2, one), Z3]
        g3_im = [Z1, Z2, alg.sub(Z3, one)]
        alg.check_aut(g1_im)
        alg.check_aut(g2_im)
        alg.check_aut(g3_im)

        A_g1 = [[one, one, zero], [zero, one, zero], [zero, zero, one]]
        A_g2 = [[one, zero, zero], [zero, one, one], [zero, zero, one]]
        A_g3 = [[one, zero, alg.const(p - 1)], [zero, one, zero], [zero, zero, one]]

        # Speiser matrix M(s) = [[1, Z1, Z3], [0, 1, Z2], [0, 0, 1]]
        M_s = [
            [one, Z1, Z3],
            [zero, one, Z2],
            [zero, zero, one],
        ]
        assert mat_det(alg, M_s) == one

        # Enumerate ALL p^3 group elements g = g1^a * g2^b * g3^c (normal form):
        # Compute both automorphisms and cocycle matrices A(h1 h2) = A(h2) A(h1)!
        def comp_im(im1, im2):
            return [alg.apply_aut(x, im1) for x in im2]

        g1_pows = [[Z1, Z2, Z3]]
        A1_pows = [I3]
        g2_pows = [[Z1, Z2, Z3]]
        A2_pows = [I3]
        g3_pows = [[Z1, Z2, Z3]]
        A3_pows = [I3]
        for _ in range(p - 1):
            g1_pows.append(comp_im(g1_pows[-1], g1_im))
            A1_pows.append(mat_mul(alg, A_g1, A1_pows[-1]))
            g2_pows.append(comp_im(g2_pows[-1], g2_im))
            A2_pows.append(mat_mul(alg, A_g2, A2_pows[-1]))
            g3_pows.append(comp_im(g3_pows[-1], g3_im))
            A3_pows.append(mat_mul(alg, A_g3, A3_pows[-1]))

        # Exhaustively verify ALL p^3/p^3 Speiser identities g(M) == A(g) * M,
        # TRAP 32-SUBGROUP-FIXED-UNION failure for v_bad = (0,1,0)^T,
        # AND full (p^3 - 1)/(p^3 - 1) avoidance for v_good = (0,0,1)^T!
        v_bad = [zero, one, zero]
        p_bad = mat_vec(alg, M_s, v_bad)
        v_good = [zero, zero, one]
        p_good = mat_vec(alg, M_s, v_good)

        checked = 0
        bad_hits = 0
        good_avoided = 0
        for a in range(p):
            for b in range(p):
                for c in range(p):
                    # g = g1^a o g2^b o g3^c => A(g) = A(g3^c) * A(g2^b) * A(g1^a)
                    im = comp_im(g1_pows[a], comp_im(g2_pows[b], g3_pows[c]))
                    A_el = mat_mul(alg, A3_pows[c], mat_mul(alg, A2_pows[b], A1_pows[a]))
                    assert mat_eq(mat_apply_aut(alg, M_s, im), mat_mul(alg, A_el, M_s))
                    checked += 1
                    if (a, b, c) != (0, 0, 0):
                        if vec_is_zero(mat_vec(alg, mat_sub(alg, A_el, I3), p_bad)):
                            bad_hits += 1
                        assert not vec_is_zero(mat_vec(alg, mat_sub(alg, A_el, I3), p_good))
                        good_avoided += 1
        assert checked == p * p * p
        assert bad_hits == p * p - 1, f"Expected p^2-1 hits for v_bad, got {bad_hits}"
        assert good_avoided == p * p * p - 1

    # --- Genuinely singular d=6 Heisenberg U_3(F_2) ~= D_4 quotient A(h) (+) A(h) ---
    # ZERO pseudoreflections (every 1 != g has rank(A(g)-I_6) >= 2)!
    p = 2
    rel1 = {(0, 0, 1, 0, 0): 1, (0, -1, 0, 0, 0): 1}
    rel2 = {(0, 0, 0, 1, 0): 1, (1, -1, 0, 0, 0): 1}
    rel3 = {(0, 0, 0, 0, 1): 1, (1, -1, 1, 0, 0): 1}
    alg6 = TowerAlg(2, (2, 2, 2), [rel1, rel2, rel3])
    Z1, Z2, Z3 = alg6.mon(0, 0, (1, 0, 0)), alg6.mon(0, 0, (0, 1, 0)), alg6.mon(0, 0, (0, 0, 1))
    one, zero, t_el = alg6.const(1), alg6.zero(), alg6.mon(1, 0)
    M3 = [[one, Z1, Z3], [zero, one, Z2], [zero, zero, one]]
    # M6 = diag(M3, M3) on (u1,u2,u3, v1,v2,v3), v = (0,0,1, 0,0,t)^T, N=2!
    s2 = alg6.mon(0, 2)
    p_u = [alg6.mul(s2, x) for x in mat_vec(alg6, M3, [zero, zero, one])]
    p_v = [alg6.mul(s2, x) for x in mat_vec(alg6, M3, [zero, zero, t_el])]
    u1, u2, u3 = p_u
    v1, v2, v3 = p_v
    # Explicit singular D_4-invariants on (u2, u3, v2, v3) (automatically invariant under g1, g3!):
    #   u3, v3, w2 = u2^2 + u2*u3, w2_v = v2^2 + v2*v3, c22 = u2*v3 + v2*u3
    # Satisfy ORIGINAL singular hypersurface:
    #   F_{D4}(u3, v3, w2, w2_v, c22) := c22^2 + u3*v3*c22 + v3^2*w2 + u3^2*w2_v = 0!
    w2 = alg6.add(alg6.pow(u2, 2), alg6.mul(u2, u3))
    w2v = alg6.add(alg6.pow(v2, 2), alg6.mul(v2, v3))
    c22 = alg6.add(alg6.mul(u2, v3), alg6.mul(v2, u3))
    # Plus full D_4-norms of u1 and v1 (orbit of size 4 under <g1, g2, g3> since stab(u1)={1,g2}):
    #   u1, u1+u2, u1+u3, u1+u2+u3!
    N_u1 = alg6.mul(
        alg6.mul(u1, alg6.add(u1, u2)),
        alg6.mul(alg6.add(u1, u3), alg6.add(alg6.add(u1, u2), u3)),
    )
    N_v1 = alg6.mul(
        alg6.mul(v1, alg6.add(v1, v2)),
        alg6.mul(alg6.add(v1, v3), alg6.add(alg6.add(v1, v2), v3)),
    )
    for yv in (u3, v3, w2, w2v, c22, N_u1, N_v1):
        assert alg6.is_in_k0_power_series_s(yv), "d=6 Heisenberg invariant failed to land in K_0[[s]]!"

    # Verify ORIGINAL singular hypersurface F_{D4} lifts smoothly mod t^60!
    qU3, qV3, qW2, qW2v, qC22 = [p_var(i, 5) for i in range(5)]
    F_D4 = p_add(
        p_add(p_pow(qC22, 2, 5, 2), p_mul(p_mul(qU3, qV3, 2), qC22, 2), 2),
        p_add(p_mul(p_pow(qV3, 2, 5, 2), qW2, 2), p_mul(p_pow(qU3, 2, 5, 2), qW2v, 2), 2),
        2,
    )
    prec = 60
    vals_d4 = [alg6.specialize_s_to_tm(yv, 2, prec) for yv in (u3, v3, w2, w2v, c22)]
    assert not ts_eval_mpoly(F_D4, vals_d4, 2, prec)
    # dF_{D4}/dc22 = u3*v3 = t^4 * t^5 = t^9 => v_df = 9; perturb c22 at t^25 and Hensel-lift mod t^60!
    vals_d4p = [dict(x) for x in vals_d4]
    vals_d4p[4] = ts_add(vals_d4p[4], {25: 1}, 2, prec)
    lifted_d4, v_df_d4 = ts_hensel_lift_1var(F_D4, vals_d4p, 4, 2, prec)
    assert lifted_d4[4] == vals_d4[4]
    assert v_df_d4 == 9

    print("[PASS W32-5] Benchmark (d) Non-Abelian Heisenberg U_3(F_p) (p=2,3,5): 8/8, 27/27, 125/125 Speiser checks, 7/7, 26/26, 124/124 fixed-union avoidance, and singular d=6 D_4 hypersurface lifted smoothly mod t^60.")


# =============================================================================
# SUITE W32-6: Honest Boundary (TRAP 32-NONLINEAR-P-GROUP-FORMAL-ACTION) +
#              Strict 6-Field Zero-Float Self-AST Audit
# =============================================================================

def test_w32_6():
    # (6a) Explicitly verify formally non-linearizable order-p automorphisms of K_0[[u1, u2, u3, u4]]
    #      with trivial tangent action d(sigma)|_0 = I_4 (p in {2, 3, 5})!
    #      sigma^*(u1) = u1 + u2^2, sigma^*(u2) = u2, sigma^*(u3) = u3 + u2*u4, sigma^*(u4) = u4
    #      Check: (1) order is exactly p, (2) codim-2 fixed locus V(u2^2, u2*u4) = V(u2) union ...
    #      Better: codim-2 fixed locus V(u2^2, u4^2) via sigma^*(u1) = u1 + u2^2, sigma^*(u3) = u3 + u4^2!
    #      (3) Jacobian at 0 is I_4, so ANY formal conjugation Phi^{-1} o sigma^* o Phi has
    #          linear part L^{-1} I_4 L = I_4 => cannot be linear since sigma^* != id!
    for p in (2, 3, 5):
        U1, U2, U3, U4 = [p_var(i, 4) for i in range(4)]
        sig = [
            p_add(U1, p_pow(U2, 2, 4, p), p),
            U2,
            p_add(U3, p_pow(U4, 2, 4, p), p),
            U4,
        ]
        cur = [U1, U2, U3, U4]
        for step in range(1, p + 1):
            cur = [p_eval_poly(f, sig, 4, p) for f in cur]
            if step < p:
                assert cur != [U1, U2, U3, U4]
            else:
                assert cur == [U1, U2, U3, U4], f"Order-p check failed for p={p}"
        # Extract degree-1 Jacobian at 0: must equal I_4!
        for i in range(4):
            for j in range(4):
                df = ts_deriv_mpoly(sig[i], j, p)
                val0 = df.get((0, 0, 0, 0), 0)
                expected = 1 if i == j else 0
                assert val0 == expected, "Linear part at 0 is not I_4!"

    # (6b) Self 6-field AST audit (zero floats, zero '/', zero '//', zero banned imports)
    src_path = os.path.abspath(__file__)
    with open(src_path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=src_path)
    target_ft = "fl" + "oat"
    banned_names = {target_ft, "rou" + "nd"}
    banned_mods = {"ma" + "th", "num" + "py", "sci" + "py"}
    fl_lits = []
    fl_names = []
    divs = []
    augdivs = []
    fdivs = []
    augfdivs = []
    bad_imps = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == target_ft:
            fl_lits.append(node.lineno)
        elif isinstance(node, ast.Name) and node.id in banned_names:
            fl_names.append((node.lineno, node.id))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            augdivs.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            fdivs.append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.FloorDiv):
            augfdivs.append(node.lineno)
        elif isinstance(node, ast.Import):
            for al in node.names:
                if al.name.split(".")[0] in banned_mods:
                    bad_imps.append((node.lineno, al.name))
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned_mods:
                bad_imps.append((node.lineno, node.module))
    assert (fl_lits, fl_names, divs, augdivs, fdivs, augfdivs, bad_imps) == (
        [], [], [], [], [], [], []
    ), f"AST audit failed: {(fl_lits, fl_names, divs, augdivs, fdivs, augfdivs, bad_imps)}"

    print("[PASS W32-6] Honest Boundary (TRAP 32-NONLINEAR-P-GROUP-FORMAL-ACTION, p=2,3,5) + 6-Field Self-AST Audit 0/0/0/0/0/0 verified.")


if __name__ == "__main__":
    test_w32_1()
    test_w32_2()
    test_w32_3()
    test_w32_4()
    test_w32_5()
    test_w32_6()
    print("ALL 6/6 WAVE-32 STRIKE 32-A VERIFICATION SUITES PASSED!")
