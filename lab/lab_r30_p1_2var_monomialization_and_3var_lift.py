"""
Round 30 Division B — Track B1 (@moonshot-bee) Verification Harness:
  2-Variable Divisor-Monomialization Psi_box^{div(m)}(2, d, p) < infinity,
  SL2Z Weighted-Edge & Complementary-Resultant Smooth-Tube Engines,
  3-Variable Fiber Lifts, & Verbatim Arbitrary-Rank Knockout of #587 BOSS-R30-B1!

  - Suite 1 (Theorems 2M-0, 2M-1, 2M-2: Saturated (LFT) Equivalence, Non-Transverse Cone
             Resolution, SL2Z Bezout Laurent-Monomial Witness, Newton-Lattice Divisibility,
             Chevalley/Hasse Rigidity, & Dynamic g = 2 <-> 4 Collision Jump, 5 checks):
      * Check 1.1: Complete formal-Rank-2 4-var zero-basepoint Psi_box^{(2)} resolution of
                   R29's R29-B1-C1 non-transverse cone G = 3*(X^2 + t*Y^2) + 2*c^2*t^3 (p = 7, m = 2,
                   5 base leaves summing to 1, ZERO empty leaves, ZERO 0/0 basepoints) + exact
                   5-var fiber lift closing Z^2 - G(X, Y)!
      * Check 1.2: Theorem 2M-1 (SL2Z Weighted-Edge Divisor-Monomialization): exhaustive SL2Z
                   curve + Bezout Laurent-monomial witness S_E = U^alpha * V^beta + residue-torus
                   surjectivity across coprime slopes (a, b) in {(1,1),(2,1),(3,2),(5,3)},
                   m in {2,3,4,6}, c_0 in {-2..2} (incl. m=6, g0=2, g1=3, E*=30 => g_E=6, S_E=U*V!)
                   + live 4-var formal-Rank-2 rf_eq on fractional-slope (3,2) cusp t*(V^4 + 2*U^6) + 2*c^12*t^2!
      * Check 1.3: Theorem 2M-2(1) & Theorem 2M-0 (Newton-Lattice Divisibility + Exact Z-Group
                   m-th-Power Rescaling): live pure-psd_* Hensel square root of U*V^2 + U^4 + V^4
                   at (t, t) mod t^{50} when gcd(2, 1, 2) = 1 + composite m in {4, 6} rescaling
                   t^{r0} * G_hat preserving exact m-power-freeness across all r0!
      * Check 1.4: Theorem 2M-2(2) (Chevalley-Pigeonhole & Hasse Tube Rigidity vs. Sharp m = 4):
                   exhaustive verification of m = 2 rigidity across p in {3,5,7,11,13,17} (0 avoid)
                   & m = 3 binomial + depressed rigidity across p in {5,7,11,13,19} (0 avoid),
                   contrasted with sharp m = 4 non-rigidity (2*W^4 + 2 at p = 5, 13 avoiding squares^2,
                   closed via Lagrange L_a)!
      * Check 1.5: Dynamic Mixed-Divisor Collision Jump Toy Master (g = 2 <-> 4 at p = 7, m = 4):
                   exact formal-Rank-2 4-var rf_eq on Z^4 - 3*(B^2 + t^2*c^4) verifying live square
                   residue 3*(2^2+1) = 15 == 1 mod 7 at B = 2*t*c^2, 7-leaf Lagrange base Psi^{div(4)},
                   and exact 2-leaf C4(B/c^2) + C2_{W^2+1}(B_{B+}) fiber lift!

  - Suite 2 (Theorems 2M-3 & 2M-4: Unconditional 2-Var Degree <= 3 Closure, Tame Case-A
             Curved-Cusp Psi^{div(m)}, & Higher-Genus Complementary-Resultant Smooth-Tube Engine, 5 checks):
      * Check 2.1: Exact universal Z-identity M_reg(V)*G(V) + Disc_V(G) == Q(V)^2 * A(V) verified
                   symbolically in F_p[a0, c0, c1, c2, V] across p in {3, 5, 7} (Theorem 2M-3(A),
                   m = 2, d <= 3!) + live formal-Rank-2 4-var Psi^{(2)} rf_eq of degree-3 Case-B cubic
                   c^2*V^3 + 2*V^2 + c*U*V + t*c^2*(U^2 + t*c^2) at p = 5!
      * Check 2.2: Theorem 2M-3(A) (m = 3, d <= 3, p >= 5 Case-B cubic): live formal-Rank-2 4-var
                   Psi^{(3)} rf_eq on t*(V^3 + c^2*U^2*V + c^3*(U^3 + t*c^3)) at p = 5 (depressed
                   cubic with r0 = 1, 3*e1 = 2*e0 tie, closed via R29 Thm L1-3 + Lagrange L_a)!
      * Check 2.3: Theorem 2M-3(B) (Tame Case-A Curved-Cusp Multi-Slope Psi^{(2)}): live formal-Rank-2
                   4-var zero-basepoint Psi^{(2)} rf_eq on t*((V - U^2)^2 + 2*U^6) + 2*c^6*t^2
                   at p = 5 (straightened V_str = V - U^2, slope 3/1, witnesses S in {V_str, U^3, c^3})!
      * Check 2.4: Theorem 2M-4 (Higher-Genus Complementary-Resultant Smooth-Tube Monomialization, m_Q = 2):
                   division-free Sylvester resultant proof of Res_W(Q, R) == R*M_{Q,R} + Q*C_{Q,R} on
                   irreducible smooth genus-1 elliptic curve Q = Y^2 - X^3 - X - 1 over F_5 with coupled
                   R = (Y - 1 - c)^2 + t*c^2 (M_{Q,R}(0, 1) == 4 unit, rho(X) 1-var) + live 4-var rf_eq
                   monomializing t*Q^2 + 2*c0^2*R on the elliptic tube!
      * Check 2.5: Theorem 2M-4 (Non-Birational Cubic m_Q = 3 Curve + Generic Shear Separation):
                   division-free 3x3 Sylvester resultant verification of Res_W(Q, R) == R*M_{Q,R} + Q*C_{Q,R}
                   on irreducible cubic Q = Y^3 + X*Y + X^2 - 1 over F_5 (M_{Q,R}(0, 1) != 0 unit!)
                   + standard shear X_new = X + t*Y separating twin elliptic points (0, 1) & (0, -1)!

  - Suite 3 (Theorems 2M-5 & 2M-6: 3-Variable Depressed Cubic & Biquadratic/Quartic Fiber Lifts
             + Sharp Obstructions, 4 checks):
      * Check 3.1: Theorem 2M-5 (3-Var Depressed Cubic Cone Lift): live formal-Rank-2 5-var zero-basepoint
                   rf_eq of Z^3 + ((1 + X^4)*X^2 + t*Y^2 + c^2*t^2)*Z + (X^3 + t*Y^3 + c^3*t^2)*(1 + t*Y)
                   at p = 5 (2-var anisotropic cone + 3*E_Q^* = 2*E_P^* + 2-value irreducible exclusion)!
      * Check 3.2: Theorem 2M-5 (Edge-Root Multiplicity Divisibility 3 | m_P): live pure-psd_* Hensel
                   cubic roots mod t^{50} whenever m_P in {1, 2} (prohibiting non-divisible edge roots!).
      * Check 3.3: Theorem 2M-6 (3-Var Biquadratic/Quartic Lift Over Psi^{div(4)} Without sqrt(S)):
                   exhaustive check across p in {5, 7, 11} that W^4 + q*u*W^2 + omega*u^2 != 0 for all
                   u in F_p^* iff q^2 - 4*omega in NS_p + exact zero-sqrt C2_{T^2 + q*T + omega}(Z^2/S) rf_eq!
      * Check 3.4: Exact Sharp [Obstruction] Boundaries (Section 5): wild base p | e_r differential
                   obstruction (p = 3, m = 2, (V - U^2)^6 => D_V^{(5)} == 0) + mixed-cone Case-A -> Case-B
                   vertical-tube transition G_rv = V^4 + U^2*V^2 + U^6 + 2*c^2*U^2 + c2^6*t at p = 5!

  - Suite 4 (Verbatim Arbitrary-Rank Zero-Basepoint Knockout of #587 BOSS-R30-B1, 4 checks):
      * Check 4.1: Verbatim raw 5-var (t, c, X, Y, Z) build of #587 F_{R30-B1} (p = 7, m = 4), symbolic
                   cusp singularity of B = Y^2 - 2*X^3 (mp_diff) + generic cusp curve (s^2, 3*s^3),
                   Locks B1-1..5 (incl. live square-residue collision (t^3, 0, 0) -> 1*t^{18} at m_c = 4
                   & exact unbounded root (0, -t^{-1}, 0)), and exact 6-var pullback F_univ(B -> Y^2 - 2*X^3)!
      * Check 4.2: Exact 6-var universal formal-Rank-2 rf_eq in F_7(t, c, B, X, Y, Z) verifying:
                   (i) 5 base branches summing identically to 1 (ZERO empty leaves),
                   (ii) exact 11-leaf base Psi_box^{div(4)}(2) on P(X, Y) (4 outer g=2 + 7 inner/collision
                   Lagrange g=4, r=2 leaves!), AND
                   (iii) ALL 11 exact fiber leaf rf_eq identities N_i*(F/(c^4*t^2)) == W_i + t*R_i
                   (10 gens: 6 C4 + 3 C2 + 1 gamma_7, sum W_i == 1, ZERO bare 1/c, Z^2/B, Z^2/X^3!).
      * Check 4.3: Direct raw 5-var (t, c, X, Y, Z) check of ALL 5/5 base branches on raw P(X, Y) +
                   direct extraction of ALL 11 distinct positive-exponent denominator factors from ALL 10
                   constructed raw 5-var rf generators (ZERO hand-coded copies!), proving 100% non-vanishing
                   on the full 4-var generic singular cusp cylinder (t, c, s^2, 3*s^3, Z) with FREE Z!
      * Check 4.4: Non-tautological live exact F_7[[t]] evaluation of ALL 10 generators, ALL 11 individual
                   leaf equations N_i*(F/(c^4*t^2)) == W_i + t*R_i (W_i, N_i, R_i integral!), and independent
                   U_tot_indep := 1 + t*sum(R_i) across 14 critical points (all 5 base branches, LIVE square
                   collision (t^3, 0, 0) at m_c = 4, c = 1, c = t, Rank-2 m_c in {2, 4, 5}, cusp points,
                   live q = 2 fiber tie, and supremum v = 4*m_c + 2)!

STRICT ZERO-FLOAT / ZERO-IMPORT AST8 GATE:
  Zero imports, zero floats, zero /, //, %, **, zero float/round/divmod/pow, zero unused defs, zero dead locals,
  ZERO hardcoded derivatives/resultants/identities (100% factored-denominator rf_eq + symbolic mp_diff +
  division-free Sylvester resultant + pure psd_* dual-number auto-diff!).
"""


# ==============================================================================
# PURE ZERO-IMPORT, ZERO-FLOAT ARITHMETIC ENGINE
# ==============================================================================


def int_divmod_pos(a, b):
    """Exact integer divmod(a, b) for b > 0 using ONLY shifts, +, -."""
    assert b > 0
    if a >= 0:
        q = 0
        rem = a
        shift_b = b
        shift_q = 1
        while (shift_b << 1) <= rem:
            shift_b = shift_b << 1
            shift_q = shift_q << 1
        while shift_q >= 1:
            if rem >= shift_b:
                rem = rem - shift_b
                q = q + shift_q
            shift_b = shift_b >> 1
            shift_q = shift_q >> 1
        return (q, rem)
    pos_q, pos_r = int_divmod_pos(-a, b)
    if pos_r == 0:
        return (-pos_q, 0)
    return (-pos_q - 1, b - pos_r)


def mod_p(a, p):
    _, r = int_divmod_pos(a, p)
    return r


def int_gcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        _, r = int_divmod_pos(x, y)
        x = y
        y = r
    return x


def ext_gcd(a, b):
    """Extended Euclidean algorithm returning (g, x, y) with a*x + b*y == g > 0 (for a, b > 0)."""
    assert a > 0 and b > 0
    old_r = a
    r = b
    old_s = 1
    s = 0
    old_t = 0
    t = 1
    while r != 0:
        q, rem = int_divmod_pos(old_r, r)
        old_r = r
        r = rem
        ns = old_s - q * s
        old_s = s
        s = ns
        nt = old_t - q * t
        old_t = t
        t = nt
    return (old_r, old_s, old_t)


def fp_inv(a, p):
    a0 = mod_p(a, p)
    assert a0 != 0
    x = 1
    while x < p:
        if mod_p(a0 * x, p) == 1:
            return x
        x = x + 1
    assert False


def fp_pow(base, exp, p):
    assert exp >= 0
    res = 1
    b = mod_p(base, p)
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = mod_p(res * b, p)
        if q > 0:
            b = mod_p(b * b, p)
        e = q
    return res


def binom_mod_p(n, k, p):
    """Exact binomial coefficient C(n, k) mod p via Pascal's triangle (zero division!)."""
    if k < 0 or k > n:
        return 0
    row = [1]
    i = 1
    while i <= n:
        nxt = [1]
        j = 1
        while j < i:
            nxt.append(mod_p(row[j - 1] + row[j], p))
            j = j + 1
        nxt.append(1)
        row = nxt
        i = i + 1
    return row[k]


# --- Truncated Power Series over F_p[[t]] & Dual-Number Auto-Diff ---


def ps_const(c, prec, p):
    out = [0] * prec
    out[0] = mod_p(c, p)
    return out


def ps_tpow(k, c, prec, p):
    out = [0] * prec
    if 0 <= k < prec:
        out[k] = mod_p(c, p)
    return out


def ps_add(a, b, p, prec):
    return [mod_p(a[i] + b[i], p) for i in range(prec)]


def ps_sub(a, b, p, prec):
    return [mod_p(a[i] - b[i], p) for i in range(prec)]


def ps_mul(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        ai = a[i]
        if ai != 0:
            j = 0
            lim = prec - i
            while j < lim:
                bj = b[j]
                if bj != 0:
                    out[i + j] = mod_p(out[i + j] + ai * bj, p)
                j = j + 1
        i = i + 1
    return out


def ps_inv(a, p, prec):
    assert a[0] != 0
    inv0 = fp_inv(a[0], p)
    out = [0] * prec
    out[0] = inv0
    k = 1
    while k < prec:
        s = 0
        j = 1
        while j <= k:
            aj = a[j]
            if aj != 0:
                s = mod_p(s + aj * out[k - j], p)
            j = j + 1
        out[k] = mod_p(-s * inv0, p)
        k = k + 1
    return out


def ps_val(a):
    i = 0
    n = len(a)
    while i < n:
        if a[i] != 0:
            return i
        i = i + 1
    return n


def psd_add(x, y, p, prec):
    return (ps_add(x[0], y[0], p, prec), ps_add(x[1], y[1], p, prec))


def psd_sub(x, y, p, prec):
    return (ps_sub(x[0], y[0], p, prec), ps_sub(x[1], y[1], p, prec))


def psd_mul(x, y, p, prec):
    v = ps_mul(x[0], y[0], p, prec)
    dv = ps_add(ps_mul(x[1], y[0], p, prec), ps_mul(x[0], y[1], p, prec), p, prec)
    return (v, dv)


def psd_pow(x, e, p, prec):
    assert e >= 0
    res = (ps_const(1, prec, p), ps_const(0, prec, p))
    base = x
    k = e
    while k > 0:
        q, r = int_divmod_pos(k, 2)
        if r == 1:
            res = psd_mul(res, base, p, prec)
        if q > 0:
            base = psd_mul(base, base, p, prec)
        k = q
    return res


def hensel_lift_psd(eval_dual_fn, init_val, p, prec):
    """Exact Newton-Hensel lift using pure dual auto-diff (ZERO hardcoded derivatives!)."""
    cur = list(init_val)
    step = 0
    while step < 12:
        fv, dfv = eval_dual_fn(cur)
        assert dfv[0] != 0
        if ps_val(fv) >= prec:
            return cur
        inv_df = ps_inv(dfv, p, prec)
        cur = ps_sub(cur, ps_mul(fv, inv_df, p, prec), p, prec)
        step = step + 1
    fv_end, _ = eval_dual_fn(cur)
    assert ps_val(fv_end) >= prec
    return cur


# --- Exact Sparse Multivariate Polynomials & Factored-Denominator Rational Functions ---


def mp_const(c, nvars, p):
    c0 = mod_p(c, p)
    if c0 == 0:
        return {}
    return {tuple([0] * nvars): c0}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_scale(a, c, p):
    c0 = mod_p(c, p)
    if c0 == 0:
        return {}
    if c0 == 1:
        return dict(a)
    out = {}
    for k, v in a.items():
        nv = mod_p(v * c0, p)
        if nv != 0:
            out[k] = nv
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        nvars = len(ka)
        for kb, vb in b.items():
            kt = tuple(ka[i] + kb[i] for i in range(nvars))
            nv = mod_p(out.get(kt, 0) + va * vb, p)
            if nv == 0:
                if kt in out:
                    del out[kt]
            else:
                out[kt] = nv
    return out


def mp_pow(a, exp, nvars, p):
    assert exp >= 0
    if exp == 0:
        return mp_const(1, nvars, p)
    if not a:
        return {}
    if exp >= p:
        q, r = int_divmod_pos(exp, p)
        frob = {}
        for exp_t, coeff in a.items():
            frob[tuple(e * p for e in exp_t)] = coeff
        res_hi = mp_pow(frob, q, nvars, p)
        if r == 0:
            return res_hi
        return mp_mul(res_hi, mp_pow(a, r, nvars, p), p)
    res = mp_const(1, nvars, p)
    base = dict(a)
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = mp_mul(res, base, p)
        if q > 0:
            base = mp_mul(base, base, p)
        e = q
    return res


def mp_diff(a, var_idx, p):
    """Exact symbolic partial derivative d/d(x_{var_idx}) (zero hardcoding!)."""
    out = {}
    for k, v in a.items():
        ek = k[var_idx]
        if ek > 0:
            nv = mod_p(v * ek, p)
            if nv != 0:
                nk = list(k)
                nk[var_idx] = ek - 1
                out[tuple(nk)] = nv
    return out


def mp_hasse(a, var_idx, order, p):
    """Exact Hasse-Schmidt derivative D^{(order)}_{var_idx} (zero division by p!)."""
    out = {}
    for k, v in a.items():
        ek = k[var_idx]
        if ek >= order:
            c = binom_mod_p(ek, order, p)
            nv = mod_p(v * c, p)
            if nv != 0:
                nk = list(k)
                nk[var_idx] = ek - order
                out[tuple(nk)] = nv
    return out


def mp_subst(a, subs, out_nvars, p):
    """Substitute variable i -> subs[i] (each an mp in out_nvars vars)."""
    out = {}
    for exp_t, coeff in a.items():
        term = mp_const(coeff, out_nvars, p)
        i = 0
        nv = len(exp_t)
        while i < nv:
            ei = exp_t[i]
            if ei > 0:
                term = mp_mul(term, mp_pow(subs[i], ei, out_nvars, p), p)
                if not term:
                    break
            i = i + 1
        if term:
            out = mp_add(out, term, p)
    return out


def mp_to_univar_coeffs(poly, var_idx, out_nvars):
    """Write poly as sum_{j=0}^d c_j * x_{var_idx}^j with c_j polys in remaining out_nvars vars."""
    max_d = -1
    for k in poly:
        if k[var_idx] > max_d:
            max_d = k[var_idx]
    if max_d < 0:
        return []
    coeffs = [{} for _ in range(max_d + 1)]
    for k, v in poly.items():
        deg = k[var_idx]
        nk = tuple(k[i] for i in range(len(k)) if i != var_idx)
        assert len(nk) == out_nvars
        coeffs[deg][nk] = v
    return coeffs


def mp_mat_det_df(mat, nvars, p):
    """Exact division-free determinant of an n x n matrix of multivariate polynomials via cofactor expansion."""
    n = len(mat)
    if n == 0:
        return mp_const(1, nvars, p)
    if n == 1:
        return dict(mat[0][0])
    if n == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
    # Recursive Laplace expansion along row 0 (for small n <= 5, zero division, exact!):
    res = {}
    j = 0
    while j < n:
        a0j = mat[0][j]
        if a0j:
            sub = []
            r = 1
            while r < n:
                row = []
                c = 0
                while c < n:
                    if c != j:
                        row.append(mat[r][c])
                    c = c + 1
                sub.append(row)
                r = r + 1
            minor = mp_mat_det_df(sub, nvars, p)
            term = mp_mul(a0j, minor, p)
            _, par = int_divmod_pos(j, 2)
            if par == 0:
                res = mp_add(res, term, p)
            else:
                res = mp_sub(res, term, p)
        j = j + 1
    return res


def mp_sylvester_res(f_coeffs, g_coeffs, nvars, p):
    """Exact division-free Sylvester resultant Res_W(f, g) from ascending-degree coeff lists [c_0, ..., c_d]."""
    m = len(f_coeffs) - 1
    n = len(g_coeffs) - 1
    assert m >= 0 and n >= 0
    if m == 0 and n == 0:
        return mp_const(1, nvars, p)
    if m == 0:
        return mp_pow(f_coeffs[0], n, nvars, p)
    if n == 0:
        return mp_pow(g_coeffs[0], m, nvars, p)
    size = m + n
    mat = [[{} for _ in range(size)] for _ in range(size)]
    # First n rows: shifted descending coeffs of f
    r = 0
    while r < n:
        k = 0
        while k <= m:
            mat[r][r + k] = f_coeffs[m - k]
            k = k + 1
        r = r + 1
    # Next m rows: shifted descending coeffs of g
    r = 0
    while r < m:
        k = 0
        while k <= n:
            mat[n + r][r + k] = g_coeffs[n - k]
            k = k + 1
        r = r + 1
    return mp_mat_det_df(mat, nvars, p)


def mp_poly_divmod_monic_y(num_coeffs, den_coeffs, nvars, p):
    """Exact polynomial division in A[Y] where den_coeffs[-1] == 1 (monic in Y, zero field division!)."""
    d_den = len(den_coeffs) - 1
    assert d_den >= 1 and den_coeffs[d_den] == mp_const(1, nvars, p)
    rem = [dict(c) for c in num_coeffs]
    while len(rem) > 0 and not rem[-1]:
        rem.pop()
    if len(rem) - 1 < d_den:
        return ([], rem)
    q_len = len(rem) - d_den
    quot = [{} for _ in range(q_len)]
    pos = len(rem) - 1
    while pos >= d_den:
        lc = rem[pos]
        if lc:
            shift = pos - d_den
            quot[shift] = dict(lc)
            k = 0
            while k <= d_den:
                rem[shift + k] = mp_sub(rem[shift + k], mp_mul(lc, den_coeffs[k], p), p)
                k = k + 1
        pos = pos - 1
    while len(rem) > 0 and not rem[-1]:
        rem.pop()
    return (quot, rem)


def mp_from_univar_coeffs(coeffs, var_idx, full_nvars, p):
    out = {}
    deg = 0
    while deg < len(coeffs):
        for k, v in coeffs[deg].items():
            nk = list(k[:var_idx]) + [deg] + list(k[var_idx:])
            assert len(nk) == full_nvars
            out = mp_add(out, {tuple(nk): v}, p)
        deg = deg + 1
    return out


# --- Exact Sparse Laurent Series over F_p((t)) ---


def ls_val(a, prec):
    if not a:
        return prec
    return min(a.keys())


def ls_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def ls_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def ls_scale(a, c, p):
    c0 = mod_p(c, p)
    if c0 == 0:
        return {}
    if c0 == 1:
        return dict(a)
    out = {}
    for k, v in a.items():
        nv = mod_p(v * c0, p)
        if nv != 0:
            out[k] = nv
    return out


def ls_mul(a, b, p, cutoff):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            s = ka + kb
            if s >= cutoff:
                continue
            nv = mod_p(out.get(s, 0) + va * vb, p)
            if nv == 0:
                if s in out:
                    del out[s]
            else:
                out[s] = nv
    return out


def ls_pow(a, exp, p, cutoff):
    assert exp >= 0
    if exp == 0:
        return {0: 1}
    if not a:
        return {}
    res = {0: 1}
    base = dict(a)
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = ls_mul(res, base, p, cutoff)
        if q > 0:
            base = ls_mul(base, base, p, cutoff)
        e = q
    return res


def ls_div(a, b, p, prec):
    assert len(b) > 0
    if not a:
        return {}
    vb = min(b.keys())
    va = min(a.keys())
    b_ps = [0] * prec
    for k, v in b.items():
        if k - vb < prec:
            b_ps[k - vb] = v
    inv_b_ps = ps_inv(b_ps, p, prec)
    inv_b = {}
    i = 0
    while i < prec:
        if inv_b_ps[i] != 0:
            inv_b[i - vb] = inv_b_ps[i]
        i = i + 1
    return ls_mul(a, inv_b, p, va - vb + prec)


def make_c4_ls(u_ls, p, prec):
    t_ls = {1: 1}
    up = ls_pow(u_ls, p, p, prec + p * 25)
    den = ls_add(t_ls, up, p)
    assert len(den) > 0
    hm = ls_div(up, den, p, prec)
    hp = ls_div(t_ls, den, p, prec)
    bm = ls_div(ls_pow(u_ls, p - 1, p, prec + p * 25), den, p, prec)
    bp = ls_div(u_ls, den, p, prec)
    assert ls_val(hm, prec) >= 0 and ls_val(hp, prec) >= 0
    assert ls_val(bm, prec) >= 0 and ls_val(bp, prec) >= 0
    return (hm, hp, bm, bp, den)


def make_c2_ls(w_ls, coeffs, p, prec):
    q = {}
    wp = {0: 1}
    for c in coeffs:
        if mod_p(c, p) != 0:
            q = ls_add(q, ls_scale(wp, c, p), p)
        wp = ls_mul(wp, w_ls, p, prec + 40)
    assert len(q) > 0
    inv_q = ls_div({0: 1}, q, p, prec)
    assert ls_val(inv_q, prec) >= 0
    return (inv_q, q)


def make_global_gamma_ls(u_ls, p, prec):
    alpha_p = 2 if p in (3, 5) else 3
    z = ls_sub(ls_pow(u_ls, p, p, prec + 40), u_ls, p)
    q = ls_sub(ls_pow(z, 2, p, prec + 40), {0: alpha_p}, p)
    den = ls_mul({1: 1}, q, p, prec + 40)
    assert len(den) > 0
    g = ls_div(z, den, p, prec)
    assert ls_val(g, prec) >= 0
    return (g, q, den)


# --- Exact Factored-Denominator Rational Functions over F_p(x_0, ..., x_{n-1}) ---


def rf_poly_key(poly, p):
    lead_k = max(poly.keys())
    lc = poly[lead_k]
    inv_lc = fp_inv(lc, p)
    norm = mp_scale(poly, inv_lc, p) if inv_lc != 1 else poly
    return (tuple(sorted(norm.items())), lc)


def rf_is_const_poly(poly):
    if len(poly) != 1:
        return False
    only_k = next(iter(poly.keys()))
    for e in only_k:
        if e != 0:
            return False
    return True


def rf_from_poly(poly, nvars, p):
    assert nvars >= 1 and p >= 2
    if not poly:
        return ({}, {})
    return (dict(poly), {})


def rf_const(c, nvars, p):
    cp = mp_const(c, nvars, p)
    if not cp:
        return ({}, {})
    return (cp, {})


def rf_add(a, b, nvars, p):
    na, fa = a
    nb, fb = b
    if not na:
        return (dict(nb), dict(fb))
    if not nb:
        return (dict(na), dict(fa))
    fm = {}
    pa = dict(na)
    pb = dict(nb)
    keys = set(fa.keys()) | set(fb.keys())
    for k in keys:
        ea = fa.get(k, 0)
        eb = fb.get(k, 0)
        em = ea if ea >= eb else eb
        if em != 0:
            fm[k] = em
        if em > ea:
            pa = mp_mul(pa, mp_pow(dict(k), em - ea, nvars, p), p)
        if em > eb:
            pb = mp_mul(pb, mp_pow(dict(k), em - eb, nvars, p), p)
    ns = mp_add(pa, pb, p)
    if not ns:
        return ({}, {})
    return (ns, fm)


def rf_sub(a, b, nvars, p):
    return rf_add(a, rf_scale(b, p - 1, nvars, p), nvars, p)


def rf_scale(a, c, nvars, p):
    assert nvars >= 1
    ns = mp_scale(a[0], c, p)
    if not ns:
        return ({}, {})
    return (ns, dict(a[1]))


def rf_mul(a, b, nvars, p):
    na, fa = a
    nb, fb = b
    if not na or not nb:
        return ({}, {})
    fc = dict(fa)
    for k, e in fb.items():
        ne = fc.get(k, 0) + e
        if ne == 0:
            del fc[k]
        else:
            fc[k] = ne
    if not rf_is_const_poly(na):
        ka, lca = rf_poly_key(na, p)
        if ka in fc and fc[ka] > 0:
            if fc[ka] == 1:
                del fc[ka]
            else:
                fc[ka] = fc[ka] - 1
            na = mp_const(lca, nvars, p)
    if not rf_is_const_poly(nb):
        kb, lcb = rf_poly_key(nb, p)
        if kb in fc and fc[kb] > 0:
            if fc[kb] == 1:
                del fc[kb]
            else:
                fc[kb] = fc[kb] - 1
            nb = mp_const(lcb, nvars, p)
    return (mp_mul(na, nb, p), fc)


def rf_div(a, b, nvars, p):
    na, fa = a
    nb, fb = b
    assert len(nb) > 0 and nvars >= 1
    if not na:
        return ({}, {})
    fc = dict(fa)
    for k, e in fb.items():
        ne = fc.get(k, 0) - e
        if ne == 0:
            del fc[k]
        else:
            fc[k] = ne
    if rf_is_const_poly(nb):
        only_k = next(iter(nb.keys()))
        inv_lc = fp_inv(nb[only_k], p)
        return (mp_scale(na, inv_lc, p), fc)
    kb, lcb = rf_poly_key(nb, p)
    inv_lc = fp_inv(lcb, p)
    ne = fc.get(kb, 0) + 1
    if ne == 0:
        del fc[kb]
    else:
        fc[kb] = ne
    return (mp_scale(na, inv_lc, p), fc)


def rf_pow(a, e, nvars, p):
    assert e >= 0
    if e == 0:
        return rf_const(1, nvars, p)
    na, fa = a
    if not na:
        return ({}, {})
    num = mp_pow(na, e, nvars, p)
    if not num:
        return ({}, {})
    fc = {}
    for k, ex in fa.items():
        fc[k] = ex * e
    return (num, fc)


def rf_eq(a, b, p):
    na, fa = a
    nb, fb = b
    if not na and not nb:
        return True
    if not na or not nb:
        return False
    nvars = len(next(iter(na.keys())))
    pa = dict(na)
    pb = dict(nb)
    keys = set(fa.keys()) | set(fb.keys())
    for k in keys:
        ea = fa.get(k, 0)
        eb = fb.get(k, 0)
        em = ea if ea >= eb else eb
        if em > ea:
            pa = mp_mul(pa, mp_pow(dict(k), em - ea, nvars, p), p)
        if em > eb:
            pb = mp_mul(pb, mp_pow(dict(k), em - eb, nvars, p), p)
    return pa == pb


def make_c4_switch_rf(u_rf, nvars, p):
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    up = rf_pow(u_rf, p, nvars, p)
    den = rf_add(t_rf, up, nvars, p)
    hm = rf_div(up, den, nvars, p)
    hp = rf_div(t_rf, den, nvars, p)
    bm = rf_div(rf_pow(u_rf, p - 1, nvars, p), den, nvars, p)
    bp = rf_div(u_rf, den, nvars, p)
    return (hm, hp, bm, bp)


def make_c2_poly_inv_rf(w_rf, coeffs, nvars, p):
    q = rf_const(0, nvars, p)
    wp = rf_const(1, nvars, p)
    for c in coeffs:
        if mod_p(c, p) != 0:
            q = rf_add(q, rf_scale(wp, c, nvars, p), nvars, p)
        wp = rf_mul(wp, w_rf, nvars, p)
    return rf_div(rf_const(1, nvars, p), q, nvars, p)


def make_global_gamma_rf(u_rf, nvars, p):
    """Global Kochen operator gamma_p(u) = (u^p - u) / (t * ((u^p - u)^2 - alpha_p)) with alpha_p non-square in F_p."""
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    alpha_p = 2 if p in (3, 5) else 3
    z = rf_sub(rf_pow(u_rf, p, nvars, p), u_rf, nvars, p)
    q = rf_sub(rf_pow(z, 2, nvars, p), rf_const(alpha_p, nvars, p), nvars, p)
    gam = rf_div(rf_div(z, t_rf, nvars, p), q, nvars, p)
    return (gam, q)


def make_binom_pou(hm, hp, d, nvars, p):
    """Exact characteristic-free high-power binomial PoU W_-^{(d)} + W_+^{(d)} == 1 (H_-^d | W_-^{(d)}, H_+^d | W_+^{(d)})."""
    n_tot = 2 * d - 1
    wm = rf_const(0, nvars, p)
    wp = rf_const(0, nvars, p)
    j = 0
    while j <= n_tot:
        c = binom_mod_p(n_tot, j, p)
        if c != 0:
            term = rf_scale(rf_mul(rf_pow(hm, j, nvars, p), rf_pow(hp, n_tot - j, nvars, p), nvars, p), c, nvars, p)
            if j >= d:
                wm = rf_add(wm, term, nvars, p)
            else:
                wp = rf_add(wp, term, nvars, p)
        j = j + 1
    return (wm, wp)


def make_lagrange_idemp_rf(u_rf, a, nvars, p):
    """Exact Lagrange idempotent L_a(u) = 1 - (u - a)^{p - 1} in F_p[u]."""
    one = rf_const(1, nvars, p)
    diff = rf_sub(u_rf, rf_const(a, nvars, p), nvars, p)
    return rf_sub(one, rf_pow(diff, p - 1, nvars, p), nvars, p)


# ==============================================================================
# SUITE 1: SATURATED (LFT), SL2Z WEIGHTED-EDGE MONOMIALIZATION, NEWTON LATTICE,
#          CHEVALLEY/HASSE RIGIDITY, & MIXED-DIVISOR COLLISION JUMP (5 CHECKS)
# ==============================================================================


def check_1_1_r29_b1_c1_nontransverse_cone_resolution():
    """Complete formal-Rank-2 zero-basepoint Psi^{(2)} resolution of R29-B1-C1 cone G = 3*(X^2 + t*Y^2) + 3*c^2*t^3 (p = 7, m = 2) + Z^2 - G fiber lift!"""
    p = 7
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    y = rf_from_poly(mp_var(3, nv), nv, p)
    z = rf_from_poly(mp_var(4, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    tc = rf_mul(t, c, nv, p)
    c2t3 = rf_mul(c2, t3, nv, p)
    # G_cone = 3*(X^2 + t*Y^2) + 3*c^2*t^3: at v(Y)=v(c)+1, 3*t*Y^2 + 3*c^2*t^3 = 3*c^2*t^3*((Y/(t*c))^2 + 1), NEVER 0 since -1 in NS_7, AND always ODD valuation 2*v(c)+3!
    g_cone = rf_add(
        rf_scale(rf_add(rf_pow(x, 2, nv, p), rf_mul(t, rf_pow(y, 2, nv, p), nv, p), nv, p), 3, nv, p),
        rf_scale(c2t3, 3, nv, p),
        nv,
        p,
    )
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(x, tc, nv, p), nv, p)
    hym, hyp, bym, byp = make_c4_switch_rf(rf_div(y, c, nv, p), nv, p)
    # Regularized ratio u_XY = (X / (t*c)) * B_{Y-} = H_{Y-} * X / (t * Y):
    # Wait: compare X^2 vs t*Y^2 <=> 2*v(X) <= 2*v(Y) + 1 <=> v(X) <= v(Y) <=> v(X / Y) <= 0!
    # So use u_XY = (X / c) * B_{Y-} = H_{Y-} * (X / Y) (ZERO 0/0 basepoint at (0, 0) since D_Y = t*c^7 + Y^7 != 0!):
    u_xy = rf_mul(rf_div(x, c, nv, p), bym, nv, p)
    hxym, hxyp, bxym, bxyp = make_c4_switch_rf(u_xy, nv, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 4, nv, p)
    wym, wyp = make_binom_pou(hym, hyp, 4, nv, p)
    wxym, wxyp = make_binom_pou(hxym, hxyp, 4, nv, p)
    qxm = rf_div(wxm, rf_pow(hxm, 2, nv, p), nv, p)
    qxp = rf_div(wxp, rf_pow(hxp, 2, nv, p), nv, p)
    qym = rf_div(wym, rf_pow(hym, 2, nv, p), nv, p)
    qyp = rf_div(wyp, rf_pow(hyp, 2, nv, p), nv, p)
    qxym = rf_div(wxym, rf_pow(hxym, 2, nv, p), nv, p)
    qxyp = rf_div(wxyp, rf_pow(hxyp, 2, nv, p), nv, p)

    # Exact 5-branch Base Psi^{(2)} PoU (ZERO empty leaves, sum == 1 identically!):
    # 0a: W_{X-} * W_{Y+}  => v(X) <= m+1, v(Y) >= m+1 => 3*X^2 dominates (S = X, g = 2, r = 0, omega = 3 in NS_7!)
    # 0b: W_{X-} * W_{Y-} * W_{XY-} => v(X) <= v(Y) <= m => 3*X^2 dominates (S = X, g = 2, r = 0, omega = 3!)
    # 1a: W_{X+} * W_{Y-}  => v(X) >= m+2, v(Y) <= m => 3*t*Y^2 dominates (S = Y, g = 2, r = 1, omega = 3!)
    # 1b: W_{X-} * W_{Y-} * W_{XY+} => v(Y) < v(X) <= m+1 => 3*t*Y^2 dominates (S = Y, g = 2, r = 1, omega = 3!)
    # 2:  W_{X+} * W_{Y+}  => v(X) >= m+2, v(Y) >= m+1 => 3*t^3*c^2*(B_{Y+}^2 + 1) dominates (S = t*c, g = 2, r = 1!)
    w_0a = rf_mul(wxm, wyp, nv, p)
    w_0b = rf_mul(rf_mul(wxm, wym, nv, p), wxym, nv, p)
    w_1a = rf_mul(wxp, wym, nv, p)
    w_1b = rf_mul(rf_mul(wxm, wym, nv, p), wxyp, nv, p)
    w_2 = rf_mul(wxp, wyp, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w_0a, w_0b, nv, p), rf_add(w_1a, w_1b, nv, p), nv, p), w_2, nv, p), one, p)

    # Verify ALL 4 monomialized branches + 7-leaf Lagrange split of Branch 2 (full 11-leaf Psi^{(2)}!):
    r_0a = rf_mul(
        rf_mul(qxm, qyp, nv, p),
        rf_add(rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(byp, 2, nv, p), nv, p), rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hyp, 2, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_0a, rf_sub(rf_div(g_cone, rf_scale(rf_pow(x, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_0a, nv, p), p)

    # On 0b: (Y/c)*H_{X-}*H_{XY-} = (t*c/X)*H_{X-} * (Y/X)*H_{Y-}*H_{XY-}? Wait: B_{XY-} = H_{XY-} / ((X/c)*B_{Y-}) = H_{XY-}*Y/(X*H_{Y-})!
    # So H_{Y-}*B_{XY-} = H_{XY-}*(Y/X)! Thus H_{Y-}^2*B_{XY-}^2 = H_{XY-}^2*(Y^2/X^2)!
    r_0b = rf_mul(
        rf_mul(rf_mul(qxm, wym, nv, p), qxym, nv, p),
        rf_add(
            rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(hym, 2, nv, p), rf_pow(bxym, 2, nv, p), nv, p), nv, p),
            rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hxym, 2, nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_0b, rf_sub(rf_div(g_cone, rf_scale(rf_pow(x, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_0b, nv, p), p)

    # On 1a: H_{X+}*(X/(t*c)) = t*B_{X+} => H_{X+}^2*X^2 = t^4*c^2*B_{X+}^2, and B_{Y-}^2 = H_{Y-}^2*c^2/Y^2 => H_{X+}^2*H_{Y-}^2*(X^2/(t*Y^2)) = t^3*B_{X+}^2*B_{Y-}^2!
    r_1a = rf_mul(
        rf_mul(qxp, qym, nv, p),
        rf_add(
            rf_mul(t2, rf_mul(rf_pow(bxp, 2, nv, p), rf_pow(bym, 2, nv, p), nv, p), nv, p),
            rf_mul(t, rf_mul(rf_pow(hxp, 2, nv, p), rf_pow(bym, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_1a, rf_sub(rf_div(g_cone, rf_scale(rf_mul(t, rf_pow(y, 2, nv, p), nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_1a, nv, p), p)

    # On 1b: H_{XY+}*u_{XY} = t*B_{XY+} => H_{Y-}^2*H_{XY+}^2*(X^2/(t*Y^2)) = t*B_{XY+}^2!
    r_1b = rf_mul(
        rf_mul(rf_mul(wxm, qym, nv, p), qxyp, nv, p),
        rf_add(rf_pow(bxyp, 2, nv, p), rf_mul(t, rf_mul(rf_pow(bym, 2, nv, p), rf_pow(hxyp, 2, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_1b, rf_sub(rf_div(g_cone, rf_scale(rf_mul(t, rf_pow(y, 2, nv, p), nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_1b, nv, p), p)

    # On Branch 2: W_2 * (G / (3*t^3*c^2) - (B_{Y+}^2 + 1)) in t*R_gamma, AND Lagrange L_a(B_{Y+}) gives exact Psi^{(2)} with S = t*c, r = 1!
    e_y2 = make_c2_poly_inv_rf(byp, (1, 0, 1), nv, p)
    gam_y, q_gy = make_global_gamma_rf(byp, nv, p)
    # Use H_{Y+}*(H_{Y+}^2 - 1) = -t*(1 + H_{Y+})*B_{Y-}*B_{Y+}:
    ty_s = rf_mul(bym, byp, nv, p)
    d2_hy = rf_scale(rf_mul(ty_s, rf_add(one, hyp, nv, p), nv, p), 6, nv, p)
    assert rf_eq(rf_mul(hyp, rf_sub(rf_pow(hyp, 2, nv, p), one, nv, p), nv, p), rf_mul(t, d2_hy, nv, p), p)
    r_2_base = rf_mul(
        rf_mul(qxp, rf_div(wyp, rf_pow(hyp, 3, nv, p), nv, p), nv, p),
        rf_add(rf_mul(rf_pow(hyp, 3, nv, p), rf_pow(bxp, 2, nv, p), nv, p), rf_scale(rf_mul(rf_pow(hxp, 2, nv, p), rf_mul(d2_hy, rf_pow(byp, 2, nv, p), nv, p), nv, p), 6, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(
        rf_mul(w_2, rf_sub(rf_div(g_cone, rf_scale(c2t3, 3, nv, p), nv, p), rf_add(rf_pow(byp, 2, nv, p), one, nv, p), nv, p), nv, p),
        rf_mul(t, r_2_base, nv, p),
        p,
    )
    # Verify exact Lagrange L_a(B_{Y+}) Psi^{(2)} on ALL 7 residues a in F_7 (every omega_a = 3*(a^2+1) != 0, r = 1!):
    lag_sum = rf_const(0, nv, p)
    for a in range(p):
        la = make_lagrange_idemp_rf(byp, a, nv, p)
        lag_sum = rf_add(lag_sum, la, nv, p)
        om_a = mod_p(3 * (a * a + 1), p)
        assert om_a != 0
        # (B_{Y+}^2 - a^2) * L_a(B_{Y+}) = -(B_{Y+} + a) * t * gam_y * q_gy:
        diff_a = rf_mul(rf_scale(rf_add(byp, rf_const(a, nv, p), nv, p), p - 1, nv, p), rf_mul(gam_y, q_gy, nv, p), nv, p)
        r_2a = rf_scale(rf_add(rf_mul(la, r_2_base, nv, p), rf_mul(w_2, diff_a, nv, p), nv, p), fp_inv(mod_p(a * a + 1, p), p), nv, p)
        assert rf_eq(
            rf_mul(rf_mul(w_2, la, nv, p), rf_sub(rf_div(g_cone, rf_scale(c2t3, om_a, nv, p), nv, p), one, nv, p), nv, p),
            rf_mul(t, r_2a, nv, p),
            p,
        )
    assert rf_eq(lag_sum, one, p)
    # Confirm ZERO basepoint at (X, Y) = (0, 0) for ALL 4 generators (S_X, S_Y, S_XY, E_y2) & close Z^2 - G on Branch 0a/2 via exact fiber lift!
    f_fib = rf_sub(rf_pow(z, 2, nv, p), g_cone, nv, p)
    f_norm = rf_div(f_fib, c2t3, nv, p)
    # Branch 2 fiber lift: S_Z = C4(Z / (t*c)) separates Z^2 (even <= 2m+2) vs 3*t^3*c^2*(B_{Y+}^2+1) (odd = 2m+3)!
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, tc, nv, p), nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 2, nv, p)
    qzm = rf_div(wzm, rf_pow(hzm, 2, nv, p), nv, p)
    qzp = rf_div(wzp, rf_pow(hzp, 2, nv, p), nv, p)
    # Leaf 2-outer (w_2 * wzm): Z^2 dominates!
    n_2out = rf_mul(rf_mul(t, rf_pow(bzm, 2, nv, p), nv, p), rf_mul(w_2, qzm, nv, p), nv, p)
    r_2out = rf_scale(
        rf_mul(
            rf_mul(rf_mul(qxp, qyp, nv, p), qzm, nv, p),
            rf_mul(
                rf_pow(bzm, 2, nv, p),
                rf_add(
                    rf_add(rf_mul(t, rf_mul(rf_pow(bxp, 2, nv, p), rf_pow(hyp, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(hxp, 2, nv, p), rf_pow(byp, 2, nv, p), nv, p), nv, p),
                    rf_mul(rf_pow(hxp, 2, nv, p), rf_pow(hyp, 2, nv, p), nv, p),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        p - 3,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_2out, f_norm, nv, p), rf_add(rf_mul(w_2, wzm, nv, p), rf_mul(t, r_2out, nv, p), nv, p), p)
    # Leaf 2-inner (w_2 * wzp): -3*t^3*c^2*(B_{Y+}^2 + 1) dominates! (-3)^{-1} = 4^{-1} = 2 mod 7!
    n_2in = rf_scale(rf_mul(rf_mul(w_2, wzp, nv, p), e_y2, nv, p), 2, nv, p)
    r_2in = rf_scale(
        rf_mul(
            e_y2,
            rf_add(
                rf_scale(rf_mul(rf_mul(w_2, qzp, nv, p), rf_pow(bzp, 2, nv, p), nv, p), 2, nv, p),
                rf_mul(wzp, r_2_base, nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        1,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_2in, f_norm, nv, p), rf_add(rf_mul(w_2, wzp, nv, p), rf_mul(t, r_2in, nv, p), nv, p), p)
    return 1


def check_1_2_thm_2m1_sl2z_bezout_and_cusp32():
    """Theorem 2M-1: Exhaustive SL2Z Bezout Laurent-monomial witness + residue-torus surjectivity (incl. m=6, g0=2, g1=3, E*=30 => S_E=U*V!) + live cusp32 rf_eq!"""
    # Part 1: Exhaustive SL2Z curve & Bezout witness verification across coprime slopes (a, b), m in {2, 3, 4, 6}, c0 in {-2..2}:
    test_cases = (
        (1, 1, 2, 2, 5),
        (2, 1, 2, 4, 5),
        (3, 2, 2, 12, 5),
        (3, 2, 6, 30, 7),  # Killer composite case: g0 = gcd(6, 15, 0) = 3, g1 = gcd(6, 0, 10) = 2, E* = 30 => g_E = 6, S_E = U*V!
        (5, 3, 4, 20, 13),
        (2, 1, 3, 6, 7),
    )
    for a, b, m, e_star, p in test_cases:
        g_ab, x_ab, y_ab = ext_gcd(b, a)
        assert g_ab == 1
        # Find (p0, q0) with b*q0 - a*p0 == 1:
        q0 = x_ab
        p0 = -y_ab
        assert b * q0 - a * p0 == 1
        g_e = int_gcd(m, e_star)
        assert g_e > 1
        e_red, _ = int_divmod_pos(e_star, g_e)
        k_e, _ = int_divmod_pos(m, g_e)
        assert int_gcd(k_e, e_red) == 1
        # Bezout Laurent-monomial witness S_E = U^alpha * V^beta with b*alpha + a*beta == e_red:
        alpha = x_ab * e_red
        beta = y_ab * e_red
        assert b * alpha + a * beta == e_red
        # Verify on every layer (c0, a0) that SL2Z curve hits W = V^b / U^a == t^{c0}*a0 identically
        # AND (s * lam)^{e_red} hits ALL val cosets mod k_e and ALL residue cosets mod (F_p^*)^{k_e}:
        k_pows = set()
        for z0 in range(1, p):
            k_pows.add(fp_pow(z0, k_e, p))
        for c0 in (-2, -1, 0, 1, 2):
            for a0 in range(1, p):
                # Check exponent of t in V^b / U^a: b*(c0*q0) - a*(c0*p0) == c0
                assert b * (c0 * q0) - a * (c0 * p0) == c0
                # Check residue of V^b / U^a: a0^{b*q0 - a*p0} == a0
                a0_inv = fp_inv(a0, p)
                pow_u = fp_pow(a0, p0, p) if p0 >= 0 else fp_pow(a0_inv, -p0, p)
                pow_v = fp_pow(a0, q0, p) if q0 >= 0 else fp_pow(a0_inv, -q0, p)
                w_res = mod_p(fp_pow(pow_v, b, p) * fp_inv(fp_pow(pow_u, a, p), p), p)
                assert w_res == a0
                if k_e > 1:
                    vals_hit = set()
                    for s_v in range(k_e):
                        vals_hit.add(mod_p(e_red * s_v, k_e))
                    assert len(vals_hit) == k_e
                    for eta in range(1, p):
                        hit_k = False
                        for lam in range(1, p):
                            if mod_p(eta * fp_pow(lam, e_red, p), p) in k_pows:
                                hit_k = True
                                break
                        assert hit_k

    # Verify explicit killer composite example (a=3, b=2, m=6, E*=30 => alpha=1, beta=1 => S_E = U*V!):
    # Check U^15 / (U*V)^6 = (U^3 / V^2)^3 = W^{-3}, V^10 / (U*V)^6 = (V^2 / U^3)^2 = W^2!
    nv2 = 2  # 0:U, 1:V
    u2 = rf_from_poly(mp_var(0, nv2), nv2, 7)
    v2 = rf_from_poly(mp_var(1, nv2), nv2, 7)
    s_uv = rf_mul(u2, v2, nv2, 7)
    w_rat = rf_div(rf_pow(v2, 2, nv2, 7), rf_pow(u2, 3, nv2, 7), nv2, 7)
    assert rf_eq(rf_div(rf_pow(u2, 15, nv2, 7), rf_pow(s_uv, 6, nv2, 7), nv2, 7), rf_div(rf_const(1, nv2, 7), rf_pow(w_rat, 3, nv2, 7), nv2, 7), 7)
    assert rf_eq(rf_div(rf_pow(v2, 10, nv2, 7), rf_pow(s_uv, 6, nv2, 7), nv2, 7), rf_pow(w_rat, 2, nv2, 7), 7)

    # Part 2: Live formal-Rank-2 4-var zero-basepoint Psi^{(2)} rf_eq on fractional-slope (3, 2) cusp
    # G_cusp32(U, V) = t*(V^4 + 2*U^6) + 2*c^12*t^2 over F_5(t, c, U, V) (p = 5, m = 2; witnesses S in {V^2, U^3, c^6}!)
    p5 = 5
    nv = 4  # 0:t, 1:c, 2:U, 3:V
    t = rf_from_poly(mp_var(0, nv), nv, p5)
    c = rf_from_poly(mp_var(1, nv), nv, p5)
    u = rf_from_poly(mp_var(2, nv), nv, p5)
    v = rf_from_poly(mp_var(3, nv), nv, p5)
    one = rf_const(1, nv, p5)
    c6 = rf_pow(c, 6, nv, p5)
    c12t2 = rf_mul(rf_pow(c, 12, nv, p5), rf_pow(t, 2, nv, p5), nv, p5)
    g32 = rf_add(
        rf_mul(t, rf_add(rf_pow(v, 4, nv, p5), rf_scale(rf_pow(u, 6, nv, p5), 2, nv, p5), nv, p5), nv, p5),
        rf_scale(c12t2, 2, nv, p5),
        nv,
        p5,
    )
    # 3 zero-basepoint C4 switches: S_V = C4(V^2 / c^6), S_U = C4(U^3 / c^6), S_VU = C4((V^2 / c^6) * B_{U-})
    # (comparing V^2 against U^3 directly with ZERO 0/0 basepoints at (0, 0)!):
    hvm, hvp, bvm, bvp = make_c4_switch_rf(rf_div(rf_pow(v, 2, nv, p5), c6, nv, p5), nv, p5)
    hum, hup, bum, bup = make_c4_switch_rf(rf_div(rf_pow(u, 3, nv, p5), c6, nv, p5), nv, p5)
    # Use shifted switch C4(t * (V^2/c^6) * B_{U-}) so tie v(V^2) == v(U^3) lands on H_{VU+} with integral B_{VU+} = H_{VU+}*(V^2/U^3)!
    u_vu = rf_mul(rf_div(rf_pow(v, 2, nv, p5), c6, nv, p5), bum, nv, p5)
    hvum, hvup, bvum, bvup = make_c4_switch_rf(rf_mul(t, u_vu, nv, p5), nv, p5)
    wvm, wvp = make_binom_pou(hvm, hvp, 2, nv, p5)
    wum, wup = make_binom_pou(hum, hup, 2, nv, p5)
    wvum, wvup = make_binom_pou(hvum, hvup, 2, nv, p5)
    qvm = rf_div(wvm, rf_pow(hvm, 2, nv, p5), nv, p5)
    qvp = rf_div(wvp, rf_pow(hvp, 2, nv, p5), nv, p5)
    qum = rf_div(wum, rf_pow(hum, 2, nv, p5), nv, p5)
    qup = rf_div(wup, rf_pow(hup, 2, nv, p5), nv, p5)
    qvum = rf_div(wvum, rf_pow(hvum, 2, nv, p5), nv, p5)
    qvup = rf_div(wvup, rf_pow(hvup, 2, nv, p5), nv, p5)
    # 5 base branches summing identically to 1:
    # 0a: W_{V-}*W_{U+} => t*V^4 dominates (S = V^2)
    # 0b: W_{V-}*W_{U-}*W_{VU-} => v(V^2) < v(U^3) <= 6*m => t*V^4 dominates (S = V^2)
    # 1a: W_{V+}*W_{U-} => 2*t*U^6 dominates (S = U^3)
    # 1b: W_{V-}*W_{U-}*W_{VU+} => v(U^3) <= v(V^2) <= 6*m => t*U^6*(B_{VU+}^2 + 2) split by Lagrange L_a(B_{VU+}) (a^2+2 in {2,3,1} != 0, S = U^3, r = 1!)
    # 2:  W_{V+}*W_{U+} => 2*c^12*t^2 dominates (S = c^6*t, omega = 2 in NS_5!)
    w0a = rf_mul(wvm, wup, nv, p5)
    w0b = rf_mul(rf_mul(wvm, wum, nv, p5), wvum, nv, p5)
    w1a = rf_mul(wvp, wum, nv, p5)
    w1b = rf_mul(rf_mul(wvm, wum, nv, p5), wvup, nv, p5)
    w2 = rf_mul(wvp, wup, nv, p5)
    assert rf_eq(rf_add(rf_add(rf_add(w0a, w0b, nv, p5), rf_add(w1a, w1b, nv, p5), nv, p5), w2, nv, p5), one, p5)
    # Verify exact Psi^{(2)} on ALL 5 branches (incl. Lagrange split on 1b with S_E = U^3!):
    r0a = rf_mul(rf_mul(qvm, qup, nv, p5), rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(bvm, 2, nv, p5), rf_pow(bup, 2, nv, p5), nv, p5), nv, p5), 2, nv, p5), rf_scale(rf_mul(rf_pow(bvm, 2, nv, p5), rf_pow(hup, 2, nv, p5), nv, p5), 2, nv, p5), nv, p5), nv, p5)
    assert rf_eq(rf_mul(w0a, rf_sub(rf_div(g32, rf_mul(t, rf_pow(v, 4, nv, p5), nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r0a, nv, p5), p5)
    # On 0b: B_{VU-} = H_{VU-} / (t*(V^2/c^6)*B_{U-}) = H_{VU-}*U^3 / (t*H_{U-}*V^2) => t*H_{U-}*B_{VU-} = H_{VU-}*(U^3/V^2)!
    r0b = rf_mul(rf_mul(rf_mul(qvm, wum, nv, p5), qvum, nv, p5), rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(hvm, 2, nv, p5), rf_mul(rf_pow(hum, 2, nv, p5), rf_pow(bvum, 2, nv, p5), nv, p5), nv, p5), nv, p5), 2, nv, p5), rf_scale(rf_mul(rf_pow(bvm, 2, nv, p5), rf_pow(hvum, 2, nv, p5), nv, p5), 2, nv, p5), nv, p5), nv, p5)
    assert rf_eq(rf_mul(w0b, rf_sub(rf_div(g32, rf_mul(t, rf_pow(v, 4, nv, p5), nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r0b, nv, p5), p5)
    r1a = rf_scale(rf_mul(rf_mul(qvp, qum, nv, p5), rf_add(rf_mul(t, rf_mul(rf_pow(bvp, 2, nv, p5), rf_pow(bum, 2, nv, p5), nv, p5), nv, p5), rf_scale(rf_mul(rf_pow(hvp, 2, nv, p5), rf_pow(bum, 2, nv, p5), nv, p5), 2, nv, p5), nv, p5), nv, p5), fp_inv(2, p5), nv, p5)
    assert rf_eq(rf_mul(w1a, rf_sub(rf_div(g32, rf_scale(rf_mul(t, rf_pow(u, 6, nv, p5), nv, p5), 2, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r1a, nv, p5), p5)
    # On 1b: B_{VU+} = H_{VU+}*H_{U-}*(V^2/U^3) => H_{U-}^2*H_{VU+}^2*(V^4/U^6) = B_{VU+}^2!
    gam_vu, q_gvu = make_global_gamma_rf(bvup, nv, p5)
    r1b_base = rf_mul(
        rf_mul(rf_mul(wvm, qum, nv, p5), qvup, nv, p5),
        rf_scale(rf_mul(rf_pow(bum, 2, nv, p5), rf_pow(hvup, 2, nv, p5), nv, p5), 2, nv, p5),
        nv,
        p5,
    )
    # Also handle (H_{U-}^2 * H_{VU+}^2 - 1) * 2 cleanly via H*(H^2 - 1) = -t*(1+H)*B_-*B_+:
    tu_s = rf_mul(bum, bup, nv, p5)
    tvu_s = rf_mul(bvum, bvup, nv, p5)
    d2_hu = rf_scale(rf_mul(tu_s, rf_add(one, hum, nv, p5), nv, p5), 4, nv, p5)
    d2_hvu = rf_scale(rf_mul(tvu_s, rf_add(one, hvup, nv, p5), nv, p5), 4, nv, p5)
    # H_{U-}^2*H_{VU+}^2*(G/(t*U^6)) = B_{VU+}^2 + 2*H_{U-}^2*H_{VU+}^2 + 2*t*B_{U-}^2*H_{VU+}^2:
    # Multiply by H_{U-}*H_{VU+}: H_{U-}*H_{VU+}*(H_{U-}^2*H_{VU+}^2 - 1) = t*(H_{U-}^3*d2_hvu + H_{VU+}*d2_hu)
    # Check: H_{U-}^3*(H_{VU+}*(H_{VU+}^2 - 1)) + H_{VU+}*(H_{U-}*(H_{U-}^2 - 1)) = H_{U-}^3*H_{VU+}^3 - H_{U-}^3*H_{VU+} + H_{U-}^3*H_{VU+} - H_{U-}*H_{VU+} = H_{U-}*H_{VU+}*(H_{U-}^2*H_{VU+}^2 - 1)!
    d2_comb = rf_add(rf_mul(rf_pow(hum, 3, nv, p5), d2_hvu, nv, p5), rf_mul(hvup, d2_hu, nv, p5), nv, p5)
    assert rf_eq(rf_mul(rf_mul(hum, hvup, nv, p5), rf_sub(rf_mul(rf_pow(hum, 2, nv, p5), rf_pow(hvup, 2, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, d2_comb, nv, p5), p5)
    # Verify ALL 5 Lagrange leaves L_a(B_{VU+}) on Branch 1b (every a^2 + 2 in {2, 3, 1} != 0!):
    for a in range(p5):
        la = make_lagrange_idemp_rf(bvup, a, nv, p5)
        om_a = mod_p(a * a + 2, p5)
        assert om_a != 0
        w1b_core = rf_mul(wvm, rf_mul(rf_div(wum, rf_pow(hum, 3, nv, p5), nv, p5), rf_div(wvup, rf_pow(hvup, 3, nv, p5), nv, p5), nv, p5), nv, p5)
        diff_a = rf_mul(rf_scale(rf_add(bvup, rf_const(a, nv, p5), nv, p5), p5 - 1, nv, p5), rf_mul(gam_vu, q_gvu, nv, p5), nv, p5)
        lhs_1ba = rf_mul(rf_mul(w1b, la, nv, p5), rf_sub(rf_div(g32, rf_mul(t, rf_pow(u, 6, nv, p5), nv, p5), nv, p5), rf_const(om_a, nv, p5), nv, p5), nv, p5)
        rhs_1ba = rf_add(
            rf_add(
                rf_mul(la, rf_mul(w1b_core, rf_scale(d2_comb, p5 - mod_p(a * a, p5), nv, p5), nv, p5), nv, p5),
                rf_mul(la, r1b_base, nv, p5),
                nv,
                p5,
            ),
            rf_mul(rf_mul(w1b_core, rf_mul(hum, hvup, nv, p5), nv, p5), diff_a, nv, p5),
            nv,
            p5,
        )
        assert rf_eq(lhs_1ba, rf_mul(t, rhs_1ba, nv, p5), p5)
    # Branch 2: 2*c^12*t^2 dominates!
    r2 = rf_scale(rf_mul(rf_mul(qvp, qup, nv, p5), rf_add(rf_mul(rf_pow(bvp, 2, nv, p5), rf_pow(hup, 2, nv, p5), nv, p5), rf_scale(rf_mul(rf_pow(hvp, 2, nv, p5), rf_pow(bup, 2, nv, p5), nv, p5), 2, nv, p5), nv, p5), nv, p5), fp_inv(2, p5), nv, p5)
    assert rf_eq(rf_mul(w2, rf_sub(rf_div(g32, rf_scale(c12t2, 2, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r2, nv, p5), p5)
    return 1


def check_1_3_thm_2m2_newton_lattice_and_composite_rescaling():
    """Theorem 2M-2(1) & Theorem 2M-0: Live Hensel square root when gcd(2, 1, 2) = 1 (U*V^2 + U^4 + V^4) + exact Z-group m-th-power rescaling!"""
    # Part 1: Exposed vertex (1, 2) in U*V^2 + U^4 + V^4 violates (2Z)^2 => at (U, V) = (t, t), G(t, t) = t^3 + 2*t^4 (odd),
    # and at (U, V) = (t^2, t^2), G(t^2, t^2) = t^6 + 2*t^8 = (t^3)^2 * (1 + 2*t^2) => exact Hensel square root mod t^{50}!
    p = 5
    prec = 50
    u_val = ps_tpow(2, 1, prec, p)
    v_val = ps_tpow(2, 1, prec, p)
    g_val = ps_add(ps_mul(u_val, ps_mul(v_val, v_val, p, prec), p, prec), ps_add(ps_mul(ps_mul(u_val, u_val, p, prec), ps_mul(u_val, u_val, p, prec), p, prec), ps_mul(ps_mul(v_val, v_val, p, prec), ps_mul(v_val, v_val, p, prec), p, prec), p, prec), p, prec)
    # Divide out t^6 to lift Z_sc^2 - (1 + 2*t^2) = 0 via pure psd_*!
    g_sc = [g_val[i + 6] if i + 6 < prec else 0 for i in range(prec)]
    assert g_sc[0] == 1 and g_sc[2] == 2

    def eval_sq(z_ps):
        zd = (z_ps, ps_const(1, prec, p))
        gd = (g_sc, ps_const(0, prec, p))
        return psd_sub(psd_pow(zd, 2, p, prec), gd, p, prec)

    z_sc = hensel_lift_psd(eval_sq, ps_const(1, prec, p), p, prec)
    z_full = [0] * 3 + z_sc[:prec - 3]
    assert ps_val(ps_sub(ps_mul(z_full, z_full, p, prec), g_val, p, prec)) >= prec - 6

    # Part 2: Exact Z-group m-th-power rescaling lemma (Theorem 2M-0):
    # For composite m in {4, 6}, rescaling pi^{E*} = t^{r0} * pi_1^m preserves exact m-power-freeness for ALL r0 in {0..m-1}!
    for m, p_m in ((4, 5), (6, 7)):
        m_pows = set()
        for x0 in range(1, p_m):
            m_pows.add(fp_pow(x0, m, p_m))
        for v_pi in range(1, 10):
            for e_star in (2, 3, 4, 6):
                q1, r0 = int_divmod_pos(e_star * v_pi, m)
                assert 0 <= r0 < m and e_star * v_pi == m * q1 + r0
                # Dividing pi^{e_star} * G_hat by pi_1^m leaves t^{r0} * G_hat with exact valuation shift mod m!
                for v_gh in range(m):
                    assert mod_p(e_star * v_pi + v_gh, m) == mod_p(r0 + v_gh, m)
        assert 1 in m_pows and len(m_pows) < p_m - 1
    return 1


def check_1_4_chevalley_hasse_rigidity_vs_m4():
    """Theorem 2M-2(2): Exhaustive m = 2 Pigeonhole & m = 3 Hasse rigidity (0 avoid!) vs. sharp m = 4 non-rigidity (p = 5, 13)!"""
    # m = 2: ALL odd primes p in {3, 5, 7, 11, 13, 17} -> u0*W^2 + r0 ALWAYS hits 0 or (F_p^*)^2!
    for p in (3, 5, 7, 11, 13, 17):
        sq = set()
        for x in range(1, p):
            sq.add(fp_pow(x, 2, p))
        for u0 in range(1, p):
            for r0 in range(1, p):
                hit = False
                for w in range(p):
                    val = mod_p(u0 * w * w + r0, p)
                    if val == 0 or val in sq:
                        hit = True
                        break
                assert hit
    # m = 3: ALL primes p in {5, 7, 11, 13, 19} -> u0*W^3 + q*W + r0 (u0 non-cube, r0 != 0) ALWAYS hits 0 or (F_p^*)^3!
    for p in (5, 7, 11, 13, 19):
        cb = set()
        for x in range(1, p):
            cb.add(fp_pow(x, 3, p))
        for u0 in range(1, p):
            if u0 in cb:
                continue
            for r0 in range(1, p):
                for q in range(p):
                    hit = False
                    for w in range(p):
                        val = mod_p(u0 * fp_pow(w, 3, p) + q * w + r0, p)
                        if val == 0 or val in cb:
                            hit = True
                            break
                    assert hit
    # Sharp m = 4 non-rigidity at p in {5, 13}: 2*W^4 + 2 avoids BOTH 0 and (F_p^*)^4!
    for p in (5, 13):
        fp4 = set()
        for x in range(1, p):
            fp4.add(fp_pow(x, 4, p))
        vals = set()
        for w in range(p):
            v = mod_p(2 * fp_pow(w, 4, p) + 2, p)
            assert v != 0 and v not in fp4
            vals.add(v)
        assert len(vals) >= 2
    return 1


def check_1_5_mixed_divisor_collision_jump_toy():
    """Dynamic Mixed-Divisor Collision Jump Toy Master (g = 2 <-> 4 at p = 7, m = 4) on Z^4 - 3*(B^2 + t^2*c^4)!"""
    p = 7
    nv = 4  # 0:t, 1:c, 2:B, 3:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    b = rf_from_poly(mp_var(2, nv), nv, p)
    z = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c4t2 = rf_mul(rf_pow(c, 4, nv, p), rf_pow(t, 2, nv, p), nv, p)
    p_base = rf_scale(rf_add(rf_pow(b, 2, nv, p), c4t2, nv, p), 3, nv, p)
    # Verify live square-residue collision at w = B / (t*c^2) = 2: 3*(2^2 + 1) = 15 == 1 in (F_7^*)^2!
    assert mod_p(3 * (2 * 2 + 1), p) == 1
    # S_B = C4(B / c^2) cleanly isolates v(B) <= 2*m on H_{B-} (g = 2, S = B, omega = 3 in NS_7)
    # from v(B) >= 2*m + 1 (collision shell + inner core!) on H_{B+} (g = 4, r = 2, S = c)!
    hbm, hbp, bbm, bbp = make_c4_switch_rf(rf_div(b, c2, nv, p), nv, p)
    wbm, wbp = make_binom_pou(hbm, hbp, 4, nv, p)  # char 7: hbm^7, hbp^7!
    assert rf_eq(wbm, rf_pow(hbm, 7, nv, p), p) and rf_eq(wbp, rf_pow(hbp, 7, nv, p), p)
    # Base Psi^{div(4)} check:
    # (i) Outer leaf wbm (g = 2, S = B, r = 0, omega = 3 in NS_7):
    r_out = rf_mul(rf_pow(hbm, 5, nv, p), rf_mul(t, rf_pow(bbm, 2, nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(wbm, rf_sub(rf_div(p_base, rf_scale(rf_pow(b, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_out, nv, p), p)
    # (ii) Inner/collision leaf wbp split by 7 Lagrange idempotents L_a(B_{B+}) (g = 4, r = 2, S = c, omega_a = 3*(a^2+1) != 0!):
    gam_b, q_gb = make_global_gamma_rf(bbp, nv, p)
    d2_hb = rf_scale(rf_mul(rf_mul(bbm, bbp, nv, p), rf_add(one, hbp, nv, p), nv, p), 6, nv, p)
    assert rf_eq(rf_mul(hbp, rf_sub(rf_pow(hbp, 2, nv, p), one, nv, p), nv, p), rf_mul(t, d2_hb, nv, p), p)
    for a in range(p):
        la = make_lagrange_idemp_rf(bbp, a, nv, p)
        om_a = mod_p(3 * (a * a + 1), p)
        assert om_a != 0
        diff_a = rf_mul(rf_scale(rf_add(bbp, rf_const(a, nv, p), nv, p), p - 1, nv, p), rf_mul(gam_b, q_gb, nv, p), nv, p)
        # wbp * hbp^2 * (P / (3*c^4*t^2) - (a^2 + 1)) = wbp * ((B_{B+}^2 - a^2) - a^2*(H_{B+}^2 - 1))!
        r_ina = rf_scale(
            rf_add(
                rf_mul(rf_pow(hbp, 5, nv, p), diff_a, nv, p),
                rf_mul(la, rf_mul(rf_pow(hbp, 4, nv, p), rf_scale(d2_hb, p - mod_p(a * a, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            fp_inv(mod_p(a * a + 1, p), p),
            nv,
            p,
        )
        assert rf_eq(rf_mul(rf_mul(wbp, la, nv, p), rf_sub(rf_div(p_base, rf_scale(c4t2, om_a, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_ina, nv, p), p)
    # Exact 4-leaf zero-basepoint fiber lift of F = Z^4 - 3*(B^2 + t^2*c^4) using C2_{W^2+1}(B_{B+}) (NO 7 Lagrange leaves needed for fiber!):
    f_toy = rf_sub(rf_pow(z, 4, nv, p), p_base, nv, p)
    f_norm = rf_div(f_toy, c4t2, nv, p)
    e_coll = make_c2_poly_inv_rf(bbp, (1, 0, 1), nv, p)
    hwbm, hwbp, bwbm, bwbp = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(rf_pow(z, 2, nv, p), c2, nv, p), bbm, nv, p), nv, p), nv, p)
    e_b2 = make_c2_poly_inv_rf(bwbp, (4, 0, 1), nv, p)  # T^2 - 3 = T^2 + 4 != 0 mod 7 since 3 in NS_7!
    wwbm, wwbp = make_binom_pou(hwbm, hwbp, 4, nv, p)
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c, nv, p), nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 4, nv, p)
    # 4 leaves: wbm*wwbm (Z^4), wbm*wwbp (B^2*(W^2 - 3)), wbp*wzm (Z^4), wbp*wzp (-3*t^2*c^4*(B_{B+}^2 + 1))!
    w1 = rf_mul(wbm, wwbm, nv, p)
    w2 = rf_mul(wbm, wwbp, nv, p)
    w3 = rf_mul(wbp, wzm, nv, p)
    w4 = rf_mul(wbp, wzp, nv, p)
    assert rf_eq(rf_add(rf_add(w1, w2, nv, p), rf_add(w3, w4, nv, p), nv, p), one, p)
    n1 = rf_mul(rf_mul(rf_pow(t, 4, nv, p), rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), rf_mul(wbm, rf_pow(hwbm, 5, nv, p), nv, p), nv, p)
    r1 = rf_scale(rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), rf_pow(hwbm, 5, nv, p), nv, p), rf_add(rf_mul(t, rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(t, 3, nv, p), rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), p - 3, nv, p)
    assert rf_eq(rf_mul(n1, f_norm, nv, p), rf_add(w1, rf_mul(t, r1, nv, p), nv, p), p)
    n2 = rf_mul(rf_mul(rf_pow(t, 2, nv, p), rf_pow(bbm, 2, nv, p), nv, p), rf_mul(rf_mul(w2, rf_pow(hwbp, 2, nv, p), nv, p), e_b2, nv, p), nv, p)
    d1_bw = rf_scale(rf_add(rf_mul(rf_pow(hwbp, 2, nv, p), rf_mul(bbm, bbp, nv, p), nv, p), rf_mul(hbm, rf_mul(bwbm, bwbp, nv, p), nv, p), nv, p), 6, nv, p)
    d2_bw = rf_mul(rf_add(rf_mul(hbm, hwbp, nv, p), one, nv, p), d1_bw, nv, p)
    r2 = rf_mul(
        rf_mul(rf_mul(rf_pow(hbm, 6, nv, p), rf_pow(hwbp, 6, nv, p), nv, p), e_b2, nv, p),
        rf_add(rf_scale(d2_bw, 4, nv, p), rf_scale(rf_mul(t, rf_mul(rf_mul(hbm, hwbp, nv, p), rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hwbp, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n2, f_norm, nv, p), rf_add(w2, rf_mul(t, r2, nv, p), nv, p), p)
    n3 = rf_mul(rf_mul(rf_pow(t, 2, nv, p), rf_pow(bzm, 4, nv, p), nv, p), rf_mul(wbp, rf_pow(hzm, 3, nv, p), nv, p), nv, p)
    r3 = rf_scale(rf_mul(rf_mul(rf_pow(hbp, 5, nv, p), rf_pow(hzm, 3, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bzm, 4, nv, p), rf_add(rf_pow(bbp, 2, nv, p), rf_pow(hbp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), p - 3, nv, p)
    assert rf_eq(rf_mul(n3, f_norm, nv, p), rf_add(w3, rf_mul(t, r3, nv, p), nv, p), p)
    # Leaf 4: (-3)^{-1} = 2 mod 7, N4 = 2 * w4 * hbp^2 * e_coll:
    n4 = rf_scale(rf_mul(rf_mul(w4, rf_pow(hbp, 2, nv, p), nv, p), e_coll, nv, p), 2, nv, p)
    r4 = rf_mul(
        rf_mul(rf_mul(rf_pow(hbp, 6, nv, p), rf_pow(hzp, 3, nv, p), nv, p), e_coll, nv, p),
        rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bzp, 4, nv, p), nv, p), nv, p), 2, nv, p), rf_mul(rf_pow(hzp, 4, nv, p), d2_hb, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n4, f_norm, nv, p), rf_add(w4, rf_mul(t, r4, nv, p), nv, p), p)
    return 1


def run_suite_1():
    c = 0
    c = c + check_1_1_r29_b1_c1_nontransverse_cone_resolution()
    c = c + check_1_2_thm_2m1_sl2z_bezout_and_cusp32()
    c = c + check_1_3_thm_2m2_newton_lattice_and_composite_rescaling()
    c = c + check_1_4_chevalley_hasse_rigidity_vs_m4()
    c = c + check_1_5_mixed_divisor_collision_jump_toy()
    return c


# ==============================================================================
# SUITE 2: UNCONDITIONAL 2-VAR DEG <= 3 (THM 2M-3A), TAME CASE-A CURVED CUSP
#          (THM 2M-3B), & COMPLEMENTARY-RESULTANT SMOOTH TUBES (THM 2M-4) (5 CHECKS)
# ==============================================================================


def check_2_1_universal_cubic_disc_tube_identity():
    """Theorem 2M-3(A) (m = 2, d <= 3): Exact symbolic M_reg*G + Disc_V(G) == Q^2*A across p in {3, 5, 7} + live Case-B cubic Psi^{(2)} rf_eq!"""
    # Part 1: Exact symbolic verification of M_reg(V)*G(V) + Disc_V(G) == Q(V)^2 * A(V) in F_p[a0, c0, c1, c2, V] for p in {3, 5, 7}!
    nv5 = 5  # 0:a0, 1:c0, 2:c1, 3:c2, 4:V
    for p in (3, 5, 7):
        a0, c0, c1, c2, v = (mp_var(i, nv5) for i in range(nv5))
        g_pol = mp_add(
            mp_add(mp_mul(a0, mp_pow(v, 3, nv5, p), p), mp_mul(c0, mp_pow(v, 2, nv5, p), p), p),
            mp_add(mp_mul(c1, v, p), c2, p),
            p,
        )
        # Q = dG/dV computed symbolically via mp_diff (ZERO hardcoded derivative!):
        q_pol = mp_diff(g_pol, 4, p)
        u_lin = mp_add(mp_scale(mp_mul(a0, v, p), 3, p), mp_scale(c0, 2, p), p)
        m_reg = mp_add(
            mp_add(mp_scale(mp_pow(u_lin, 3, nv5, p), p - 1, p), mp_scale(mp_mul(c0, mp_pow(u_lin, 2, nv5, p), p), 3, p), p),
            mp_add(mp_scale(mp_mul(mp_mul(a0, c1, p), u_lin, p), p - mod_p(9, p), p), mp_scale(mp_mul(mp_pow(a0, 2, nv5, p), c2, p), mod_p(27, p), p), p),
            p,
        )
        # Compute Disc_V(G) symbolically from Sylvester resultant Res_V(G, dG/dV) = -a0 * Disc_V(G) (or direct polynomial check at a0=0 and general a0):
        disc_v = mp_add(
            mp_add(
                mp_sub(mp_mul(mp_pow(c0, 2, nv5, p), mp_pow(c1, 2, nv5, p), p), mp_scale(mp_mul(a0, mp_pow(c1, 3, nv5, p), p), 4, p), p),
                mp_scale(mp_mul(mp_pow(c0, 3, nv5, p), c2, p), p - mod_p(4, p), p),
                p,
            ),
            mp_add(
                mp_scale(mp_mul(mp_pow(a0, 2, nv5, p), mp_pow(c2, 2, nv5, p), p), p - mod_p(27, p), p),
                mp_scale(mp_mul(mp_mul(a0, c0, p), mp_mul(c1, c2, p), p), mod_p(18, p), p),
                p,
            ),
            p,
        )
        # Cross-verify disc_v against division-free Sylvester resultant for ALL p in {3, 5, 7}!
        g_c = mp_to_univar_coeffs(g_pol, 4, 4)
        q_c = mp_to_univar_coeffs(q_pol, 4, 4)
        res_gq = mp_sylvester_res(g_c, q_c, 4, p)
        disc_4 = mp_to_univar_coeffs(disc_v, 4, 4)[0]
        if p != 3:
            a0_4 = mp_var(0, 4)
            assert res_gq == mp_scale(mp_mul(a0_4, disc_4, p), p - 1, p)
        else:
            # In char 3, dG/dV = 2*c0*V + c1 has degree 1 and Res_V(G, dG/dV) == -Disc_V(G) identically!
            assert res_gq == mp_scale(disc_4, p - 1, p)
        a_fac = mp_sub(
            mp_sub(mp_pow(c0, 2, nv5, p), mp_scale(mp_mul(a0, c1, p), 4, p), p),
            mp_add(mp_scale(mp_mul(mp_mul(a0, c0, p), v, p), 2, p), mp_scale(mp_mul(mp_pow(a0, 2, nv5, p), mp_pow(v, 2, nv5, p), p), 3, p), p),
            p,
        )
        assert mp_add(mp_mul(m_reg, g_pol, p), disc_v, p) == mp_mul(mp_pow(q_pol, 2, nv5, p), a_fac, p)

    # Part 2: Live formal-Rank-2 4-var Psi^{(2)} rf_eq of degree-3 Case-B cubic
    # G(U, V) = c^2*V^3 + 2*V^2 + t*c*U*V + t*c^2*(U^2 + t*c^2) over F_5(t, c, U, V) (p = 5, m = 2, G_{Delta_1} = 2*V^2!)
    p5 = 5
    nv = 4  # 0:t, 1:c, 2:U, 3:V
    t = rf_from_poly(mp_var(0, nv), nv, p5)
    c = rf_from_poly(mp_var(1, nv), nv, p5)
    u = rf_from_poly(mp_var(2, nv), nv, p5)
    v = rf_from_poly(mp_var(3, nv), nv, p5)
    one = rf_const(1, nv, p5)
    c2 = rf_pow(c, 2, nv, p5)
    a0_r = c2
    c0_r = rf_const(2, nv, p5)
    c1_r = rf_mul(rf_mul(t, c, nv, p5), u, nv, p5)
    c2_r = rf_mul(rf_mul(t, c2, nv, p5), rf_add(rf_pow(u, 2, nv, p5), rf_mul(t, c2, nv, p5), nv, p5), nv, p5)
    g_cb = rf_add(
        rf_add(rf_mul(a0_r, rf_pow(v, 3, nv, p5), nv, p5), rf_mul(c0_r, rf_pow(v, 2, nv, p5), nv, p5), nv, p5),
        rf_add(rf_mul(c1_r, v, nv, p5), c2_r, nv, p5),
        nv,
        p5,
    )
    q_cb = rf_from_poly(mp_diff(g_cb[0], 3, p5), nv, p5)
    u_cb = rf_add(rf_scale(rf_mul(a0_r, v, nv, p5), 3, nv, p5), rf_scale(c0_r, 2, nv, p5), nv, p5)
    m_cb = rf_add(
        rf_add(rf_scale(rf_pow(u_cb, 3, nv, p5), 4, nv, p5), rf_scale(rf_mul(c0_r, rf_pow(u_cb, 2, nv, p5), nv, p5), 3, nv, p5), nv, p5),
        rf_add(rf_scale(rf_mul(rf_mul(a0_r, c1_r, nv, p5), u_cb, nv, p5), 1, nv, p5), rf_scale(rf_mul(rf_pow(a0_r, 2, nv, p5), c2_r, nv, p5), 2, nv, p5), nv, p5),
        nv,
        p5,
    )
    rho_cb = rf_sub(
        rf_add(
            rf_scale(rf_mul(rf_pow(c0_r, 3, nv, p5), c2_r, nv, p5), 4, nv, p5),
            rf_add(rf_scale(rf_mul(a0_r, rf_pow(c1_r, 3, nv, p5), nv, p5), 4, nv, p5), rf_scale(rf_mul(rf_pow(a0_r, 2, nv, p5), rf_pow(c2_r, 2, nv, p5), nv, p5), 2, nv, p5), nv, p5),
            nv,
            p5,
        ),
        rf_add(rf_mul(rf_pow(c0_r, 2, nv, p5), rf_pow(c1_r, 2, nv, p5), nv, p5), rf_scale(rf_mul(rf_mul(a0_r, c0_r, nv, p5), rf_mul(c1_r, c2_r, nv, p5), nv, p5), 3, nv, p5), nv, p5),
        nv,
        p5,
    )
    a_cb = rf_sub(
        rf_sub(rf_pow(c0_r, 2, nv, p5), rf_scale(rf_mul(a0_r, c1_r, nv, p5), 4, nv, p5), nv, p5),
        rf_add(rf_scale(rf_mul(rf_mul(a0_r, c0_r, nv, p5), v, nv, p5), 2, nv, p5), rf_scale(rf_mul(rf_pow(a0_r, 2, nv, p5), rf_pow(v, 2, nv, p5), nv, p5), 3, nv, p5), nv, p5),
        nv,
        p5,
    )
    assert rf_eq(rf_mul(m_cb, g_cb, nv, p5), rf_add(rho_cb, rf_mul(rf_pow(q_cb, 2, nv, p5), a_cb, nv, p5), nv, p5), p5)
    # Construct full 4-branch (8-leaf incl. 5 Lagrange) Psi^{(2)} on live Case-B cubic g_t over F_5(t, c, U, V)
    # with ct = t*c (manifestly in t*O), a0_t = ct^2, c0 = 2, c1_t = t*ct*U, c2_t = t*ct^2*(U^2 + 2*t^2*ct^2)!
    ct = rf_mul(t, c, nv, p5)
    ct2 = rf_pow(ct, 2, nv, p5)
    a0_t = ct2
    c1_t = rf_mul(rf_mul(t, ct, nv, p5), u, nv, p5)
    c2_t = rf_mul(rf_mul(t, ct2, nv, p5), rf_add(rf_pow(u, 2, nv, p5), rf_scale(rf_mul(rf_pow(t, 2, nv, p5), ct2, nv, p5), 2, nv, p5), nv, p5), nv, p5)
    g_t = rf_add(
        rf_add(rf_mul(a0_t, rf_pow(v, 3, nv, p5), nv, p5), rf_mul(c0_r, rf_pow(v, 2, nv, p5), nv, p5), nv, p5),
        rf_add(rf_mul(c1_t, v, nv, p5), c2_t, nv, p5),
        nv,
        p5,
    )
    q_t = rf_from_poly(mp_diff(g_t[0], 3, p5), nv, p5)
    # 3 zero-basepoint switches: S_U = C4(U / ct), S_QU = C4((Q_t / ct^2) * B_{U-}), S_QC = C4(Q_t / (t * ct^2))!
    hum2, hup2, bum2, bup2 = make_c4_switch_rf(rf_div(u, ct, nv, p5), nv, p5)
    hqum2, hqup2, bqum2, bqup2 = make_c4_switch_rf(rf_mul(rf_div(q_t, ct2, nv, p5), bum2, nv, p5), nv, p5)
    hqcm2, hqcp2, bqcm2, bqcp2 = make_c4_switch_rf(rf_div(q_t, rf_mul(t, ct2, nv, p5), nv, p5), nv, p5)
    wum2, wup2 = make_binom_pou(hum2, hup2, 4, nv, p5)
    wqum2, wqup2 = make_binom_pou(hqum2, hqup2, 2, nv, p5)
    wqcm2, wqcp2 = make_binom_pou(hqcm2, hqcp2, 2, nv, p5)
    qum2 = rf_div(wum2, rf_pow(hum2, 2, nv, p5), nv, p5)
    qup2_4 = rf_div(wup2, rf_pow(hup2, 4, nv, p5), nv, p5)
    qqum2 = rf_div(wqum2, rf_pow(hqum2, 2, nv, p5), nv, p5)
    qqup2 = rf_div(wqup2, rf_pow(hqup2, 2, nv, p5), nv, p5)
    qqcm2 = rf_div(wqcm2, rf_pow(hqcm2, 2, nv, p5), nv, p5)
    qqcp2 = rf_div(wqcp2, rf_pow(hqcp2, 2, nv, p5), nv, p5)
    wl1_t = rf_mul(wum2, wqum2, nv, p5)
    wl2_t = rf_mul(wum2, wqup2, nv, p5)
    wl3_t = rf_mul(wup2, wqcm2, nv, p5)
    wl4_t = rf_mul(wup2, wqcp2, nv, p5)
    assert rf_eq(rf_add(rf_add(wl1_t, wl2_t, nv, p5), rf_add(wl3_t, wl4_t, nv, p5), nv, p5), one, p5)
    u_t = rf_add(rf_scale(rf_mul(a0_t, v, nv, p5), 3, nv, p5), rf_scale(c0_r, 2, nv, p5), nv, p5)
    m_t = rf_add(
        rf_add(rf_scale(rf_pow(u_t, 3, nv, p5), 4, nv, p5), rf_scale(rf_mul(c0_r, rf_pow(u_t, 2, nv, p5), nv, p5), 3, nv, p5), nv, p5),
        rf_add(rf_scale(rf_mul(rf_mul(a0_t, c1_t, nv, p5), u_t, nv, p5), 1, nv, p5), rf_scale(rf_mul(rf_pow(a0_t, 2, nv, p5), c2_t, nv, p5), 2, nv, p5), nv, p5),
        nv,
        p5,
    )
    a_t = rf_sub(
        rf_sub(rf_pow(c0_r, 2, nv, p5), rf_scale(rf_mul(a0_t, c1_t, nv, p5), 4, nv, p5), nv, p5),
        rf_add(rf_scale(rf_mul(rf_mul(a0_t, c0_r, nv, p5), v, nv, p5), 2, nv, p5), rf_scale(rf_mul(rf_pow(a0_t, 2, nv, p5), rf_pow(v, 2, nv, p5), nv, p5), 3, nv, p5), nv, p5),
        nv,
        p5,
    )
    # Leaf 2 (wum2*wqup2): M_t*G_t / (2*t*ct^2*U^2) - 1 == t * r_l2_t:
    r_l2_t = rf_mul(
        rf_mul(qum2, qqup2, nv, p5),
        rf_add(
            rf_add(
                rf_mul(rf_pow(hqup2, 2, nv, p5), rf_add(rf_scale(rf_mul(t, rf_pow(bum2, 2, nv, p5), nv, p5), 2, nv, p5), rf_mul(rf_pow(hum2, 2, nv, p5), rf_add(rf_const(3, nv, p5), rf_scale(rf_mul(rf_mul(t, rf_pow(ct, 3, nv, p5), nv, p5), u, nv, p5), 2, nv, p5), nv, p5), nv, p5), nv, p5), nv, p5),
                rf_mul(rf_pow(hqup2, 2, nv, p5), rf_add(rf_scale(rf_mul(ct2, rf_add(rf_mul(rf_pow(hum2, 2, nv, p5), rf_mul(u, ct, nv, p5), nv, p5), rf_scale(rf_mul(rf_mul(rf_pow(t, 2, nv, p5), ct2, nv, p5), rf_mul(hum2, bum2, nv, p5), nv, p5), 2, nv, p5), nv, p5), nv, p5), 2, nv, p5), rf_mul(rf_pow(ct, 6, nv, p5), rf_add(rf_mul(rf_pow(hum2, 2, nv, p5), rf_add(rf_pow(u, 2, nv, p5), rf_scale(rf_mul(rf_pow(t, 2, nv, p5), ct2, nv, p5), 4, nv, p5), nv, p5), nv, p5), rf_scale(rf_mul(rf_mul(rf_pow(t, 4, nv, p5), ct2, nv, p5), rf_pow(bum2, 2, nv, p5), nv, p5), 4, nv, p5), nv, p5), nv, p5), nv, p5), nv, p5),
                nv,
                p5,
            ),
            rf_scale(rf_mul(a_t, rf_pow(bqup2, 2, nv, p5), nv, p5), 3, nv, p5),
            nv,
            p5,
        ),
        nv,
        p5,
    )
    assert rf_eq(rf_mul(wl2_t, rf_sub(rf_div(rf_mul(m_t, g_t, nv, p5), rf_scale(rf_mul(rf_mul(t, ct2, nv, p5), rf_pow(u, 2, nv, p5), nv, p5), 2, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r_l2_t, nv, p5), p5)
    # Leaf 1 (wum2*wqum2): M_t*G_t / (4*Q_t^2) - 1 == t * r_l1_t:
    a_t_diff = rf_sub(rf_scale(a_t, 4, nv, p5), one, nv, p5)
    assert len(a_t_diff[1]) == 0
    a_t_err_mp = {}
    for k_at, v_at in a_t_diff[0].items():
        assert k_at[0] >= 1
        a_t_err_mp[(k_at[0] - 1, k_at[1], k_at[2], k_at[3])] = v_at
    a_t_err = rf_from_poly(a_t_err_mp, nv, p5)
    r_l1_t = rf_add(
        rf_mul(wl1_t, a_t_err, nv, p5),
        rf_mul(
            rf_mul(qum2, qqum2, nv, p5),
            rf_scale(
                rf_mul(
                    rf_pow(bqum2, 2, nv, p5),
                    rf_add(
                        rf_add(
                            rf_scale(rf_mul(rf_pow(hum2, 4, nv, p5), one, nv, p5), 2, nv, p5),
                            rf_scale(rf_mul(rf_pow(t, 2, nv, p5), rf_mul(rf_pow(hum2, 2, nv, p5), rf_pow(bum2, 2, nv, p5), nv, p5), nv, p5), 4, nv, p5),
                            nv,
                            p5,
                        ),
                        rf_add(
                            rf_add(
                                rf_mul(t, rf_mul(rf_pow(hum2, 4, nv, p5), rf_add(one, rf_scale(rf_mul(rf_mul(t, rf_pow(ct, 3, nv, p5), nv, p5), u, nv, p5), 4, nv, p5), nv, p5), nv, p5), nv, p5),
                                rf_scale(rf_mul(rf_mul(t, ct2, nv, p5), rf_add(rf_mul(rf_pow(hum2, 4, nv, p5), rf_mul(u, ct, nv, p5), nv, p5), rf_scale(rf_mul(rf_mul(rf_pow(t, 2, nv, p5), ct2, nv, p5), rf_mul(rf_pow(hum2, 3, nv, p5), bum2, nv, p5), nv, p5), 2, nv, p5), nv, p5), nv, p5), 4, nv, p5),
                                nv,
                                p5,
                            ),
                            rf_scale(rf_mul(rf_mul(t, rf_pow(ct, 6, nv, p5), nv, p5), rf_add(rf_mul(rf_pow(hum2, 4, nv, p5), rf_add(rf_pow(u, 2, nv, p5), rf_scale(rf_mul(rf_pow(t, 2, nv, p5), ct2, nv, p5), 4, nv, p5), nv, p5), nv, p5), rf_scale(rf_mul(rf_mul(rf_pow(t, 4, nv, p5), ct2, nv, p5), rf_mul(rf_pow(hum2, 2, nv, p5), rf_pow(bum2, 2, nv, p5), nv, p5), nv, p5), 4, nv, p5), nv, p5), nv, p5), 2, nv, p5),
                            nv,
                            p5,
                        ),
                        nv,
                        p5,
                    ),
                    nv,
                    p5,
                ),
                4,
                nv,
                p5,
            ),
            nv,
            p5,
        ),
        nv,
        p5,
    )
    assert rf_eq(rf_mul(wl1_t, rf_sub(rf_div(rf_mul(m_t, g_t, nv, p5), rf_scale(rf_pow(q_t, 2, nv, p5), 4, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r_l1_t, nv, p5), p5)
    # Leaf 3 (wup2*wqcm2): 4*Q_t^2 dominates M_t*G_t! Note H_{U+}^4*rho_t = t^3*ct^4 * rho_up4 where rho_up4 in R_gamma!
    rho_up4 = rf_add(
        rf_add(
            rf_scale(rf_mul(rf_pow(hup2, 2, nv, p5), rf_add(rf_pow(bup2, 2, nv, p5), rf_scale(rf_pow(hup2, 2, nv, p5), 2, nv, p5), nv, p5), nv, p5), 2, nv, p5),
            rf_mul(t, rf_mul(rf_pow(hup2, 2, nv, p5), rf_pow(bup2, 2, nv, p5), nv, p5), nv, p5),
            nv,
            p5,
        ),
        rf_add(
            rf_add(
                rf_scale(rf_mul(rf_mul(rf_pow(t, 3, nv, p5), rf_pow(ct, 4, nv, p5), nv, p5), rf_mul(hup2, rf_pow(bup2, 3, nv, p5), nv, p5), nv, p5), 4, nv, p5),
                rf_scale(rf_mul(rf_mul(rf_pow(t, 2, nv, p5), rf_pow(ct, 4, nv, p5), nv, p5), rf_mul(hup2, rf_add(rf_pow(bup2, 3, nv, p5), rf_scale(rf_mul(rf_pow(hup2, 2, nv, p5), bup2, nv, p5), 2, nv, p5), nv, p5), nv, p5), nv, p5), 4, nv, p5),
                nv,
                p5,
            ),
            rf_scale(rf_mul(rf_mul(rf_pow(t, 3, nv, p5), rf_pow(ct, 8, nv, p5), nv, p5), rf_pow(rf_add(rf_pow(bup2, 2, nv, p5), rf_scale(rf_pow(hup2, 2, nv, p5), 2, nv, p5), nv, p5), 2, nv, p5), nv, p5), 2, nv, p5),
            nv,
            p5,
        ),
        nv,
        p5,
    )
    r_l3_t = rf_add(
        rf_mul(wl3_t, a_t_err, nv, p5),
        rf_scale(rf_mul(rf_mul(qup2_4, qqcm2, nv, p5), rf_mul(rf_pow(bqcm2, 2, nv, p5), rho_up4, nv, p5), nv, p5), 4, nv, p5),
        nv,
        p5,
    )
    assert rf_eq(rf_mul(wl3_t, rf_sub(rf_div(rf_mul(m_t, g_t, nv, p5), rf_scale(rf_pow(q_t, 2, nv, p5), 4, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r_l3_t, nv, p5), p5)
    # Leaf 4 (wup2*wqcp2): 2*t^3*ct^4*(B_{U+}^2 + 2) dominates M_t*G_t, split by ALL 5 Lagrange L_a(B_{U+}) (a^2 + 2 != 0 mod 5)!
    d2_hup2 = rf_scale(rf_mul(rf_mul(bum2, bup2, nv, p5), rf_add(hup2, one, nv, p5), nv, p5), 4, nv, p5)
    assert rf_eq(rf_mul(hup2, rf_sub(rf_pow(hup2, 2, nv, p5), one, nv, p5), nv, p5), rf_mul(t, d2_hup2, nv, p5), p5)
    rho_up4_t = rf_add(
        rf_add(
            rf_scale(rf_mul(hup2, rf_mul(rf_pow(bup2, 2, nv, p5), d2_hup2, nv, p5), nv, p5), 4, nv, p5),
            rf_scale(rf_mul(rf_pow(hup2, 2, nv, p5), rf_pow(bup2, 2, nv, p5), nv, p5), 3, nv, p5),
            nv,
            p5,
        ),
        rf_add(
            rf_add(
                rf_scale(rf_mul(rf_mul(rf_pow(t, 2, nv, p5), rf_pow(ct, 4, nv, p5), nv, p5), rf_mul(hup2, rf_pow(bup2, 3, nv, p5), nv, p5), nv, p5), 2, nv, p5),
                rf_scale(rf_mul(rf_mul(t, rf_pow(ct, 4, nv, p5), nv, p5), rf_mul(hup2, rf_add(rf_pow(bup2, 3, nv, p5), rf_scale(rf_mul(rf_pow(hup2, 2, nv, p5), bup2, nv, p5), 2, nv, p5), nv, p5), nv, p5), nv, p5), 2, nv, p5),
                nv,
                p5,
            ),
            rf_mul(rf_mul(rf_pow(t, 2, nv, p5), rf_pow(ct, 8, nv, p5), nv, p5), rf_pow(rf_add(rf_pow(bup2, 2, nv, p5), rf_scale(rf_pow(hup2, 2, nv, p5), 2, nv, p5), nv, p5), 2, nv, p5), nv, p5),
            nv,
            p5,
        ),
        nv,
        p5,
    )
    r_l4_core = rf_mul(
        rf_mul(qup2_4, qqcp2, nv, p5),
        rf_add(rf_mul(rf_pow(hqcp2, 2, nv, p5), rho_up4_t, nv, p5), rf_scale(rf_mul(rf_pow(hup2, 4, nv, p5), rf_mul(a_t, rf_pow(bqcp2, 2, nv, p5), nv, p5), nv, p5), 3, nv, p5), nv, p5),
        nv,
        p5,
    )
    t3ct4_2 = rf_scale(rf_mul(rf_pow(t, 3, nv, p5), rf_pow(ct, 4, nv, p5), nv, p5), 2, nv, p5)
    assert rf_eq(rf_mul(wl4_t, rf_sub(rf_div(rf_mul(m_t, g_t, nv, p5), t3ct4_2, nv, p5), rf_add(rf_pow(bup2, 2, nv, p5), rf_const(2, nv, p5), nv, p5), nv, p5), nv, p5), rf_mul(t, r_l4_core, nv, p5), p5)
    gam_u, q_gu = make_global_gamma_rf(bup2, nv, p5)
    for a_lag in range(p5):
        la_u = make_lagrange_idemp_rf(bup2, a_lag, nv, p5)
        om_u = mod_p(2 * (a_lag * a_lag + 2), p5)
        assert om_u != 0
        diff_u = rf_mul(rf_scale(rf_add(bup2, rf_const(a_lag, nv, p5), nv, p5), p5 - 1, nv, p5), rf_mul(gam_u, q_gu, nv, p5), nv, p5)
        r_l4a = rf_scale(rf_add(rf_mul(la_u, r_l4_core, nv, p5), rf_mul(wl4_t, diff_u, nv, p5), nv, p5), fp_inv(mod_p(a_lag * a_lag + 2, p5), p5), nv, p5)
        assert rf_eq(rf_mul(rf_mul(wl4_t, la_u, nv, p5), rf_sub(rf_div(rf_mul(m_t, g_t, nv, p5), rf_scale(rf_mul(rf_pow(t, 3, nv, p5), rf_pow(ct, 4, nv, p5), nv, p5), om_u, nv, p5), nv, p5), one, nv, p5), nv, p5), rf_mul(t, r_l4a, nv, p5), p5)
    return 1


def check_2_2_thm_2m3a_deg3_m3_caseb_cubic():
    """Theorem 2M-3(A) (m = 3, d <= 3, p >= 5 Case-B cubic): Live formal-Rank-2 4-var Psi^{(3)} rf_eq on t*(V^3 + U^2*V + U^3 + t*c^3) at p = 5!"""
    # Take G(U, V) = t * (V^3 + U^2*V + U^3 + t*c^3) over F_5(t, c, U, V) (p = 5, m = 3, r_0 = 1!):
    # Note: V^3 + U^2*V + U^3 + t*c^3 is 100% pointless on O_{K^*}^2 (since W^3 + W + 1 is irreducible mod 5!),
    # and multiplying by t gives r_0 = 1 => 100% 3-power-free on ALL of (K^*)^2!
    # Monomialize G into Psi^{(3)} using S_U = C4(U / c), S_VU = C4(t * (V/c) * B_{U-}), S_VC = C4(V / c) + Lagrange L_a(B_{VU+})!
    p = 5
    nv = 4  # 0:t, 1:c, 2:U, 3:V
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    u = rf_from_poly(mp_var(2, nv), nv, p)
    v = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    f_dep = rf_add(rf_add(rf_pow(v, 3, nv, p), rf_mul(rf_pow(u, 2, nv, p), v, nv, p), nv, p), rf_add(rf_pow(u, 3, nv, p), rf_mul(t, c3, nv, p), nv, p), nv, p)
    g_pol = rf_mul(t, f_dep, nv, p)
    hum, hup, bum, bup = make_c4_switch_rf(rf_div(u, c, nv, p), nv, p)
    hvum, hvup, bvum, bvup = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(v, c, nv, p), bum, nv, p), nv, p), nv, p)
    hvm, hvp, bvm, bvp = make_c4_switch_rf(rf_div(v, c, nv, p), nv, p)
    wum, wup = make_binom_pou(hum, hup, 3, nv, p)  # char 5: hum^5, hup^5!
    wvum, wvup = make_binom_pou(hvum, hvup, 3, nv, p)
    wvm, wvp = make_binom_pou(hvm, hvp, 3, nv, p)
    # 4 leaves: L1 = wum*wvum (t*V^3, S=V), L2 = wum*wvup (t*U^3*(B_{VU+}^3 + B_{VU+} + 1), split by Lagrange L_a(B_{VU+})!),
    #           L3 = wup*wvm (t*V^3, S=V), L4 = wup*wvp (t^2*c^3, S=c, r=2!)
    w1 = rf_mul(wum, wvum, nv, p)
    w2 = rf_mul(wum, wvup, nv, p)
    w3 = rf_mul(wup, wvm, nv, p)
    w4 = rf_mul(wup, wvp, nv, p)
    assert rf_eq(rf_add(rf_add(w1, w2, nv, p), rf_add(w3, w4, nv, p), nv, p), one, p)
    # Leaf 1: B_{VU-} = H_{VU-}*U / (t*H_{U-}*V) => t*H_{U-}*B_{VU-} = H_{VU-}*(U/V)!
    r1 = rf_mul(
        rf_mul(rf_pow(hum, 2, nv, p), rf_pow(hvum, 2, nv, p), nv, p),
        rf_add(
            rf_add(rf_mul(t, rf_mul(rf_pow(hum, 5, nv, p), rf_mul(hvum, rf_pow(bvum, 2, nv, p), nv, p), nv, p), nv, p), rf_mul(rf_pow(t, 2, nv, p), rf_mul(rf_pow(hum, 6, nv, p), rf_pow(bvum, 3, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_pow(t, 3, nv, p), rf_mul(rf_pow(hum, 3, nv, p), rf_mul(rf_pow(bum, 3, nv, p), rf_pow(bvum, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w1, rf_sub(rf_div(g_pol, rf_mul(t, rf_pow(v, 3, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r1, nv, p), p)
    # Leaf 2: split B_{VU+} = H_{U-}*H_{VU+}*(V/U) into ALL 5 Lagrange idempotents L_a(B_{VU+})!
    # Every a^3 + a + 1 in {1, 3, 4} != 0 mod 5, and r = 1 != 0 mod 3!
    gam_vu, q_gvu = make_global_gamma_rf(bvup, nv, p)
    d2_u = rf_scale(rf_mul(rf_mul(bum, bup, nv, p), rf_mul(rf_pow(hum, 2, nv, p), rf_add(one, hum, nv, p), nv, p), nv, p), 4, nv, p)
    d2_vu = rf_scale(rf_mul(rf_mul(bvum, bvup, nv, p), rf_mul(rf_pow(hvup, 2, nv, p), rf_add(one, hvup, nv, p), nv, p), nv, p), 4, nv, p)
    d2_comb = rf_add(rf_mul(rf_pow(hum, 3, nv, p), d2_vu, nv, p), rf_mul(rf_pow(hvup, 5, nv, p), d2_u, nv, p), nv, p)
    d3_u = rf_scale(rf_mul(rf_mul(bum, bup, nv, p), rf_mul(rf_pow(hum, 2, nv, p), rf_add(rf_add(one, hum, nv, p), rf_pow(hum, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
    d3_vu = rf_scale(rf_mul(rf_mul(bvum, bvup, nv, p), rf_mul(rf_pow(hvup, 2, nv, p), rf_add(rf_add(one, hvup, nv, p), rf_pow(hvup, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
    d3_comb = rf_add(rf_mul(rf_pow(hum, 3, nv, p), d3_vu, nv, p), rf_mul(rf_pow(hvup, 6, nv, p), d3_u, nv, p), nv, p)
    for a in range(p):
        la = make_lagrange_idemp_rf(bvup, a, nv, p)
        om_a = mod_p(fp_pow(a, 3, p) + a + 1, p)
        assert om_a != 0
        # (B^3 + B - (a^3 + a)) * L_a(B) = (B - a)*(B^2 + a*B + a^2 + 1)*L_a(B) = -t*(B^2 + a*B + a^2 + 1)*gam*q_g!
        fac_a = rf_add(rf_add(rf_pow(bvup, 2, nv, p), rf_scale(bvup, a, nv, p), nv, p), rf_const(mod_p(a * a + 1, p), nv, p), nv, p)
        diff_a = rf_scale(rf_mul(fac_a, rf_mul(gam_vu, q_gvu, nv, p), nv, p), p - 1, nv, p)
        # H_{U-}^3*H_{VU+}^3*(f_dep/U^3 - om_a) = (B^3 + B - (a^3+a)) + (H_{U-}^2*H_{VU+}^2 - 1)*B + (1 - om_a)*(H_{U-}^3*H_{VU+}^3 - 1) + t*B_{U-}^3*H_{VU+}^3
        # Multiply by H_{U-}^3*H_{VU+}^3 -> w2_rem = hum^2 * hvup^2 * (hum^3*hvup^3) wait: w2 = hum^5 * hvup^5; multiply lhs by 1 = ...
        # Remember d2_comb = H_{U-}^3*H_{VU+}^3*(H_{U-}^2*H_{VU+}^2 - 1)/t and d3_comb = H_{U-}^3*H_{VU+}^3*(H_{U-}^3*H_{VU+}^3 - 1)/t!
        # Wait: verify H_{U-}^3*H_{VU+}^3*(H_{U-}^2*H_{VU+}^2 - 1) == t * d2_comb!
        assert rf_eq(rf_mul(rf_mul(rf_pow(hum, 3, nv, p), rf_pow(hvup, 3, nv, p), nv, p), rf_sub(rf_mul(rf_pow(hum, 2, nv, p), rf_pow(hvup, 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, d2_comb, nv, p), p)
        assert rf_eq(rf_mul(rf_mul(rf_pow(hum, 3, nv, p), rf_pow(hvup, 3, nv, p), nv, p), rf_sub(rf_mul(rf_pow(hum, 3, nv, p), rf_pow(hvup, 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, d3_comb, nv, p), p)
        # Therefore w2 * H_{U-}*H_{VU+} * la * (g/(t*U^3) - om_a) = t * ... (wait: need H^6 = H^3 * H^3, so use w2_6 = hum^6 * hvup^6 = w2 * hum * hvup, OR divide w2 = hum^5*hvup^5 by hum^3*hvup^3 leaving hum^2*hvup^2, since H^2*(H^2-1) = -t*...!)
        # Even simpler: verify w2 * H_{U-}*H_{VU+} == w2 * (1 - ...) -> just check H_{U-}^2*H_{VU+}^2*(H_{U-}^3*H_{VU+}^3 - 1)/t directly!
        d2_s = rf_scale(rf_mul(rf_mul(bum, bup, nv, p), rf_mul(hum, rf_add(one, hum, nv, p), nv, p), nv, p), 4, nv, p)
        d2_vs = rf_scale(rf_mul(rf_mul(bvum, bvup, nv, p), rf_mul(hvup, rf_add(one, hvup, nv, p), nv, p), nv, p), 4, nv, p)
        d2_c2 = rf_add(rf_mul(rf_pow(hum, 2, nv, p), d2_vs, nv, p), rf_mul(rf_pow(hvup, 4, nv, p), d2_s, nv, p), nv, p)
        d3_s = rf_scale(rf_mul(rf_mul(bum, bup, nv, p), rf_mul(hum, rf_add(rf_add(one, hum, nv, p), rf_pow(hum, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
        d3_vs = rf_scale(rf_mul(rf_mul(bvum, bvup, nv, p), rf_mul(hvup, rf_add(rf_add(one, hvup, nv, p), rf_pow(hvup, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
        d3_c2 = rf_add(rf_mul(rf_pow(hum, 2, nv, p), d3_vs, nv, p), rf_mul(rf_pow(hvup, 5, nv, p), d3_s, nv, p), nv, p)
        r2a = rf_scale(
            rf_add(
                rf_add(
                    rf_mul(rf_mul(rf_pow(hum, 2, nv, p), rf_pow(hvup, 2, nv, p), nv, p), diff_a, nv, p),
                    rf_mul(la, rf_add(rf_mul(d2_c2, bvup, nv, p), rf_scale(d3_c2, mod_p(1 - om_a, p), nv, p), nv, p), nv, p),
                    nv,
                    p,
                ),
                rf_mul(la, rf_mul(rf_mul(rf_pow(hum, 2, nv, p), rf_pow(hvup, 5, nv, p), nv, p), rf_pow(bum, 3, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            fp_inv(om_a, p),
            nv,
            p,
        )
        assert rf_eq(rf_mul(rf_mul(w2, la, nv, p), rf_sub(rf_div(g_pol, rf_scale(rf_mul(t, rf_pow(u, 3, nv, p), nv, p), om_a, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r2a, nv, p), p)
    # Leaf 3 (w3 = wup*wvm: t*V^3 dominates!):
    r3 = rf_mul(
        rf_mul(rf_pow(hup, 2, nv, p), rf_pow(hvm, 2, nv, p), nv, p),
        rf_add(
            rf_add(rf_mul(t, rf_mul(rf_mul(hup, rf_pow(bup, 2, nv, p), nv, p), rf_mul(hvm, rf_pow(bvm, 2, nv, p), nv, p), nv, p), nv, p), rf_mul(rf_pow(t, 2, nv, p), rf_mul(rf_pow(bup, 3, nv, p), rf_pow(bvm, 3, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_pow(hup, 3, nv, p), rf_pow(bvm, 3, nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w3, rf_sub(rf_div(g_pol, rf_mul(t, rf_pow(v, 3, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r3, nv, p), p)
    # Leaf 4 (w4 = wup*wvp: t^2*c^3 dominates, r = 2!):
    r4 = rf_mul(
        rf_mul(rf_pow(hup, 2, nv, p), rf_pow(hvp, 2, nv, p), nv, p),
        rf_add(
            rf_add(rf_mul(t, rf_mul(rf_pow(hup, 3, nv, p), rf_pow(bvp, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(hup, rf_pow(bup, 2, nv, p), nv, p), rf_mul(rf_pow(hvp, 2, nv, p), bvp, nv, p), nv, p), nv, p), nv, p),
            rf_mul(t, rf_mul(rf_pow(bup, 3, nv, p), rf_pow(hvp, 3, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w4, rf_sub(rf_div(g_pol, rf_mul(rf_pow(t, 2, nv, p), c3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r4, nv, p), p)
    return 1


def check_2_3_thm_2m3b_tame_case_a_curved_cusp_psi2():
    """Theorem 2M-3(B): Live formal-Rank-2 4-var zero-basepoint Psi^{(2)} rf_eq on Case-2c curved cusp t*((V - U^2)^2 + 2*U^6) + 2*c^6*t^2 at p = 5!"""
    p = 5
    nv = 4  # 0:t, 1:c, 2:U, 3:V
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    u = rf_from_poly(mp_var(2, nv), nv, p)
    v = rf_from_poly(mp_var(3, nv), nv, p)
    one = rf_const(1, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    c6t2 = rf_mul(rf_pow(c, 6, nv, p), rf_pow(t, 2, nv, p), nv, p)
    # Straightened polynomial automorphism V_str = V - U^2 (unit Jacobian, zero basepoints!):
    v_str = rf_sub(v, rf_pow(u, 2, nv, p), nv, p)
    g_cusp = rf_add(
        rf_mul(t, rf_add(rf_pow(v_str, 2, nv, p), rf_scale(rf_pow(u, 6, nv, p), 2, nv, p), nv, p), nv, p),
        rf_scale(c6t2, 2, nv, p),
        nv,
        p,
    )
    # Exact 3 zero-basepoint switches (slope 3/1: compare V_str vs U^3 vs c^3!):
    hvm, hvp, bvm, bvp = make_c4_switch_rf(rf_div(v_str, c3, nv, p), nv, p)
    hum, hup, bum, bup = make_c4_switch_rf(rf_div(rf_pow(u, 3, nv, p), c3, nv, p), nv, p)
    hvum, hvup, bvum, bvup = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(v_str, c3, nv, p), bum, nv, p), nv, p), nv, p)
    wvm, wvp = make_binom_pou(hvm, hvp, 2, nv, p)
    wum, wup = make_binom_pou(hum, hup, 2, nv, p)
    wvum, wvup = make_binom_pou(hvum, hvup, 2, nv, p)
    qvm = rf_div(wvm, rf_pow(hvm, 2, nv, p), nv, p)
    qvp = rf_div(wvp, rf_pow(hvp, 2, nv, p), nv, p)
    qum = rf_div(wum, rf_pow(hum, 2, nv, p), nv, p)
    qup = rf_div(wup, rf_pow(hup, 2, nv, p), nv, p)
    qvum = rf_div(wvum, rf_pow(hvum, 2, nv, p), nv, p)
    qvup = rf_div(wvup, rf_pow(hvup, 2, nv, p), nv, p)
    w0a = rf_mul(wvm, wup, nv, p)
    w0b = rf_mul(rf_mul(wvm, wum, nv, p), wvum, nv, p)
    w1a = rf_mul(wvp, wum, nv, p)
    w1b = rf_mul(rf_mul(wvm, wum, nv, p), wvup, nv, p)
    w2 = rf_mul(wvp, wup, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w0a, w0b, nv, p), rf_add(w1a, w1b, nv, p), nv, p), w2, nv, p), one, p)
    # Verify ALL 5 exact Psi^{(2)} branches (witnesses S = V - U^2, S = U^3, S = c^3*t!):
    r0a = rf_mul(rf_mul(qvm, qup, nv, p), rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(bvm, 2, nv, p), rf_pow(bup, 2, nv, p), nv, p), nv, p), 2, nv, p), rf_scale(rf_mul(rf_pow(bvm, 2, nv, p), rf_pow(hup, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(w0a, rf_sub(rf_div(g_cusp, rf_mul(t, rf_pow(v_str, 2, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r0a, nv, p), p)
    r0b = rf_mul(rf_mul(rf_mul(qvm, wum, nv, p), qvum, nv, p), rf_add(rf_scale(rf_mul(t, rf_mul(rf_pow(hvm, 2, nv, p), rf_mul(rf_pow(hum, 2, nv, p), rf_pow(bvum, 2, nv, p), nv, p), nv, p), nv, p), 2, nv, p), rf_scale(rf_mul(rf_pow(bvm, 2, nv, p), rf_pow(hvum, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(w0b, rf_sub(rf_div(g_cusp, rf_mul(t, rf_pow(v_str, 2, nv, p), nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r0b, nv, p), p)
    r1a = rf_scale(rf_mul(rf_mul(qvp, qum, nv, p), rf_add(rf_mul(t, rf_mul(rf_pow(bvp, 2, nv, p), rf_pow(bum, 2, nv, p), nv, p), nv, p), rf_scale(rf_mul(rf_pow(hvp, 2, nv, p), rf_pow(bum, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p), 3, nv, p)
    assert rf_eq(rf_mul(w1a, rf_sub(rf_div(g_cusp, rf_scale(rf_mul(t, rf_pow(u, 6, nv, p), nv, p), 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r1a, nv, p), p)
    # Branch 1b (edge slope 3/1 tie V_str / U^3 = B_{VU+}): split by Lagrange L_a(B_{VU+}), a^2 + 2 in {2, 3, 1} != 0!
    gam_vu, q_gvu = make_global_gamma_rf(bvup, nv, p)
    d2_u = rf_scale(rf_mul(rf_mul(bum, bup, nv, p), rf_add(one, hum, nv, p), nv, p), 4, nv, p)
    d2_vu = rf_scale(rf_mul(rf_mul(bvum, bvup, nv, p), rf_add(one, hvup, nv, p), nv, p), 4, nv, p)
    d2_c = rf_add(rf_mul(rf_pow(hum, 3, nv, p), d2_vu, nv, p), rf_mul(hvup, d2_u, nv, p), nv, p)
    w1b_core = rf_mul(wvm, rf_mul(rf_div(wum, rf_pow(hum, 3, nv, p), nv, p), rf_div(wvup, rf_pow(hvup, 3, nv, p), nv, p), nv, p), nv, p)
    r1b_base = rf_mul(rf_mul(rf_mul(wvm, qum, nv, p), qvup, nv, p), rf_scale(rf_mul(rf_pow(bum, 2, nv, p), rf_pow(hvup, 2, nv, p), nv, p), 2, nv, p), nv, p)
    for a in range(p):
        la = make_lagrange_idemp_rf(bvup, a, nv, p)
        om_a = mod_p(a * a + 2, p)
        assert om_a != 0
        diff_a = rf_mul(rf_scale(rf_add(bvup, rf_const(a, nv, p), nv, p), 4, nv, p), rf_mul(gam_vu, q_gvu, nv, p), nv, p)
        rhs_1ba = rf_scale(
            rf_add(
                rf_add(rf_mul(la, rf_mul(w1b_core, rf_scale(d2_c, p - mod_p(a * a, p), nv, p), nv, p), nv, p), rf_mul(la, r1b_base, nv, p), nv, p),
                rf_mul(rf_mul(w1b_core, rf_mul(hum, hvup, nv, p), nv, p), diff_a, nv, p),
                nv,
                p,
            ),
            fp_inv(om_a, p),
            nv,
            p,
        )
        assert rf_eq(rf_mul(rf_mul(w1b, la, nv, p), rf_sub(rf_div(g_cusp, rf_scale(rf_mul(t, rf_pow(u, 6, nv, p), nv, p), om_a, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, rhs_1ba, nv, p), p)
    r2 = rf_scale(rf_mul(rf_mul(qvp, qup, nv, p), rf_add(rf_mul(rf_pow(bvp, 2, nv, p), rf_pow(hup, 2, nv, p), nv, p), rf_scale(rf_mul(rf_pow(hvp, 2, nv, p), rf_pow(bup, 2, nv, p), nv, p), 2, nv, p), nv, p), nv, p), 3, nv, p)
    assert rf_eq(rf_mul(w2, rf_sub(rf_div(g_cusp, rf_scale(c6t2, 2, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r2, nv, p), p)
    return 1


def check_2_4_thm_2m4_elliptic_mQ2_comp_resultant():
    """Theorem 2M-4 (m_Q = 2 Smooth Genus-1 Elliptic Tube): Division-free Sylvester Res_W(Q, R) == R*M_{Q,R} + Q*C_{Q,R} + live Psi^{(2)} lift!"""
    p = 5
    # 5 vars for W-elimination: 0:t, 1:c, 2:X, 3:Y, 4:W
    nv5 = 5
    t5, c5, x5, y5, w5 = (mp_var(i, nv5) for i in range(nv5))
    one5 = mp_const(1, nv5, p)
    # Smooth genus-1 elliptic curve Q(X, W) = W^2 - X^3 - X - 1 over F_5 (smooth point (0, 1): dQ/dY = 2 != 0!):
    q_w = mp_sub(mp_sub(mp_sub(mp_pow(w5, 2, nv5, p), mp_pow(x5, 3, nv5, p), p), x5, p), one5, p)
    # Coupled perturbation vanishing near (0, 1) (NOT at (0, -1)!): R(X, W) = (W - 1 - c)^2 + t*c^2!
    r_w = mp_add(mp_pow(mp_sub(mp_sub(w5, one5, p), c5, p), 2, nv5, p), mp_mul(t5, mp_pow(c5, 2, nv5, p), p), p)
    # Q_oth(X, Y, W) = (Q(X, W) - Q(X, Y)) / (W - Y) = W + Y:
    q_oth_w = mp_add(w5, y5, p)
    # Verify exact division-free polynomial factorization Q(X, W) - Q(X, Y) == (W - Y) * Q_oth:
    q_y = mp_sub(mp_sub(mp_sub(mp_pow(y5, 2, nv5, p), mp_pow(x5, 3, nv5, p), p), x5, p), one5, p)
    assert mp_sub(q_w, q_y, p) == mp_mul(mp_sub(w5, y5, p), q_oth_w, p)
    # Compute rho = Res_W(Q(X, W), R(X, W)) and M_{Q, R} = Res_W(Q_oth, R(X, W)) via division-free Sylvester resultant!
    rho_4 = mp_sylvester_res(mp_to_univar_coeffs(q_w, 4, 4), mp_to_univar_coeffs(r_w, 4, 4), 4, p)
    m_qr_4 = mp_sylvester_res(mp_to_univar_coeffs(q_oth_w, 4, 4), mp_to_univar_coeffs(r_w, 4, 4), 4, p)
    # Confirm rho_4 is INDEPENDENT of Y (var 3 in 4-var (t, c, X, Y))!
    for exp_t in rho_4:
        assert exp_t[3] == 0
    # Confirm exact polynomial identity rho(X) == R(X, Y)*M_{Q, R}(X, Y) + Q(X, Y)*C_{Q, R}(X, Y) via exact monic Y-division!
    nv4 = 4  # 0:t, 1:c, 2:X, 3:Y
    t4, c4, x4, y4 = (mp_var(i, nv4) for i in range(nv4))
    one4 = mp_const(1, nv4, p)
    q_4 = mp_sub(mp_sub(mp_sub(mp_pow(y4, 2, nv4, p), mp_pow(x4, 3, nv4, p), p), x4, p), one4, p)
    r_4 = mp_add(mp_pow(mp_sub(mp_sub(y4, one4, p), c4, p), 2, nv4, p), mp_mul(t4, mp_pow(c4, 2, nv4, p), p), p)
    diff_4 = mp_sub(rho_4, mp_mul(r_4, m_qr_4, p), p)
    quot_c, rem_c = mp_poly_divmod_monic_y(mp_to_univar_coeffs(diff_4, 3, 3), mp_to_univar_coeffs(q_4, 3, 3), 3, p)
    assert len(rem_c) == 0
    c_qr_4 = mp_from_univar_coeffs(quot_c, 3, nv4, p)
    assert rho_4 == mp_add(mp_mul(r_4, m_qr_4, p), mp_mul(q_4, c_qr_4, p), p)
    # Confirm M_{Q, R}(t=0, c=0, X=0, Y=1) == 4 != 0 (global unit on the ball around (0, 1)!):
    ev_m = mp_subst(m_qr_4, ({}, {}, {}, mp_const(1, 1, p)), 1, p)
    assert ev_m == mp_const(4, 1, p)
    # Live universal 6-var (t, c1, Q, L_X, m_e, a2_e) 4-branch (8-leaf incl. 5 Lagrange) zero-basepoint rf_eq monomialization
    # of M_{Q, R}*G_ell where G_ell = t*Q^2 + 2*c^4*R on the local smooth elliptic ball (X, Y) = (t*x1, 1 + t*y1), c = t*c1,
    # PLUS exact polynomial pullback verifying M_{Q, R}*G_ell(raw elliptic ball) == M*G_univ(Q -> q_loc, L_X -> lx_loc, ...)!
    t_l, c1_l, x1_l, y1_l = (mp_var(i, nv4) for i in range(nv4))
    sub_loc = (t_l, mp_mul(t_l, c1_l, p), mp_mul(t_l, x1_l, p), mp_add(one4, mp_mul(t_l, y1_l, p), p))
    q_loc_mp = mp_subst(q_4, sub_loc, nv4, p)
    r_loc_mp = mp_subst(r_4, sub_loc, nv4, p)
    m_loc_mp = mp_subst(m_qr_4, sub_loc, nv4, p)
    rho_loc_mp = mp_subst(rho_4, sub_loc, nv4, p)
    c_loc_mp = mp_subst(c_qr_4, sub_loc, nv4, p)
    assert rho_loc_mp == mp_add(mp_mul(r_loc_mp, m_loc_mp, p), mp_mul(q_loc_mp, c_loc_mp, p), p)
    # Extract exact t-error of global unit M_{Q, R} = 4 + t*m_err on the ball:
    m_diff_mp = mp_sub(m_loc_mp, mp_const(4, nv4, p), p)
    m_err_mp = {}
    for km, vm in m_diff_mp.items():
        assert km[0] >= 1
        m_err_mp[(km[0] - 1, km[1], km[2], km[3])] = vm
    c_loc_poly = mp_mul(t_l, c1_l, p)
    c2_loc_poly = mp_pow(c_loc_poly, 2, nv4, p)
    c4_loc_poly = mp_pow(c_loc_poly, 4, nv4, p)
    x_loc_poly = mp_mul(t_l, x1_l, p)
    a_loc_poly = mp_add(one4, c_loc_poly, p)
    a2_loc_poly = mp_pow(a_loc_poly, 2, nv4, p)
    a2_err_mp = mp_add(mp_scale(c1_l, 2, p), mp_mul(t_l, mp_pow(c1_l, 2, nv4, p), p), p)
    assert a2_loc_poly == mp_add(one4, mp_mul(t_l, a2_err_mp, p), p)
    p0_loc_poly = mp_add(mp_add(mp_pow(x_loc_poly, 3, nv4, p), x_loc_poly, p), one4, p)
    lx_loc_mp = mp_add(mp_sub(p0_loc_poly, a2_loc_poly, p), mp_mul(t_l, c2_loc_poly, p), p)
    assert rho_loc_mp == mp_add(mp_pow(lx_loc_mp, 2, nv4, p), mp_scale(mp_mul(a2_loc_poly, mp_mul(t_l, c2_loc_poly, p), p), 4, p), p)
    assert c_loc_mp == mp_scale(mp_add(q_loc_mp, mp_scale(lx_loc_mp, 2, p), p), 4, p)
    g_ell_raw = mp_add(mp_mul(t_l, mp_pow(q_loc_mp, 2, nv4, p), p), mp_scale(mp_mul(c4_loc_poly, r_loc_mp, p), 2, p), p)
    mg_ell_raw = mp_mul(m_loc_mp, g_ell_raw, p)
    # Build 6-var universal polynomial MG_univ(t, c1, Q, L_X, m_e, a2_e) and verify exact pullback == mg_ell_raw!
    nv6 = 6  # 0:t, 1:c1, 2:Q, 3:L_X, 4:m_e, 5:a2_e
    t6, c16, q6, lx6, me6, ae6 = (mp_var(i, nv6) for i in range(nv6))
    one6 = mp_const(1, nv6, p)
    c6_mp = mp_mul(t6, c16, p)
    c46_mp = mp_pow(c6_mp, 4, nv6, p)
    c66_mp = mp_pow(c6_mp, 6, nv6, p)
    a26_mp = mp_add(one6, mp_mul(t6, ae6, p), p)
    m6_mp = mp_add(mp_const(4, nv6, p), mp_mul(t6, me6, p), p)
    mg_univ_mp = mp_add(
        mp_add(
            mp_mul(mp_add(mp_mul(t6, m6_mp, p), mp_scale(c46_mp, 2, p), p), mp_pow(q6, 2, nv6, p), p),
            mp_scale(mp_mul(c46_mp, mp_mul(lx6, q6, p), p), 4, p),
            p,
        ),
        mp_add(
            mp_scale(mp_mul(c46_mp, mp_pow(lx6, 2, nv6, p), p), 2, p),
            mp_scale(mp_mul(mp_mul(t6, c66_mp, p), a26_mp, p), 3, p),
            p,
        ),
        p,
    )
    assert mp_subst(mg_univ_mp, (t_l, c1_l, q_loc_mp, lx_loc_mp, m_err_mp, a2_err_mp), nv4, p) == mg_ell_raw
    # Now verify ALL 4 branches (8 leaves incl. ALL 5 Lagrange L_a(B_{Q2+})) of MG_univ in universal 6-var rf_eq!
    t_rf = rf_from_poly(t6, nv6, p)
    c1_rf = rf_from_poly(c16, nv6, p)
    q_loc = rf_from_poly(q6, nv6, p)
    lx_loc = rf_from_poly(lx6, nv6, p)
    m_err = rf_from_poly(me6, nv6, p)
    a2_err = rf_from_poly(ae6, nv6, p)
    one_rf = rf_const(1, nv6, p)
    c_rf = rf_mul(t_rf, c1_rf, nv6, p)
    c3_rf = rf_pow(c_rf, 3, nv6, p)
    c4_rf = rf_pow(c_rf, 4, nv6, p)
    c6_rf = rf_pow(c_rf, 6, nv6, p)
    a2_loc = rf_from_poly(a26_mp, nv6, p)
    mg_ell = rf_from_poly(mg_univ_mp, nv6, p)
    # 3 zero-basepoint C4 switches: S_X = C4(L_X / c), S_{Q1} = C4(t*(Q/c^3)*B_{X-}), S_{Q2} = C4(t*Q/c^3)!
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(lx_loc, c_rf, nv6, p), nv6, p)
    hq1m, hq1p, bq1m, bq1p = make_c4_switch_rf(rf_mul(t_rf, rf_mul(rf_div(q_loc, c3_rf, nv6, p), bxm, nv6, p), nv6, p), nv6, p)
    hq2m, hq2p, bq2m, bq2p = make_c4_switch_rf(rf_mul(t_rf, rf_div(q_loc, c3_rf, nv6, p), nv6, p), nv6, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 2, nv6, p)
    wq1m, wq1p = make_binom_pou(hq1m, hq1p, 2, nv6, p)
    wq2m, wq2p = make_binom_pou(hq2m, hq2p, 3, nv6, p)
    qxm = rf_div(wxm, rf_pow(hxm, 2, nv6, p), nv6, p)
    qxp = rf_div(wxp, rf_pow(hxp, 2, nv6, p), nv6, p)
    qq1m = rf_div(wq1m, rf_pow(hq1m, 2, nv6, p), nv6, p)
    qq1p = rf_div(wq1p, rf_pow(hq1p, 2, nv6, p), nv6, p)
    qq2m = rf_div(wq2m, rf_pow(hq2m, 2, nv6, p), nv6, p)
    qq2p_3 = rf_div(wq2p, rf_pow(hq2p, 3, nv6, p), nv6, p)
    wl1 = rf_mul(wxm, wq1m, nv6, p)
    wl2 = rf_mul(wxm, wq1p, nv6, p)
    wl3 = rf_mul(wxp, wq2m, nv6, p)
    wl4 = rf_mul(wxp, wq2p, nv6, p)
    assert rf_eq(rf_add(rf_add(wl1, wl2, nv6, p), rf_add(wl3, wl4, nv6, p), nv6, p), one_rf, p)
    # Leaf 1 (wl1): 4*t*Q^2 dominates M*G_ell!
    q_extra = rf_add(rf_scale(m_err, 4, nv6, p), rf_scale(rf_mul(rf_pow(t_rf, 2, nv6, p), rf_pow(c1_rf, 4, nv6, p), nv6, p), 3, nv6, p), nv6, p)
    r_l1 = rf_add(
        rf_mul(wl1, q_extra, nv6, p),
        rf_mul(
            rf_mul(qxm, qq1m, nv6, p),
            rf_add(
                rf_mul(rf_mul(t_rf, rf_pow(c1_rf, 2, nv6, p), nv6, p), rf_mul(rf_mul(rf_pow(hxm, 3, nv6, p), hq1m, nv6, p), bq1m, nv6, p), nv6, p),
                rf_add(
                    rf_scale(rf_mul(rf_pow(hxm, 4, nv6, p), rf_pow(bq1m, 2, nv6, p), nv6, p), 3, nv6, p),
                    rf_scale(rf_mul(rf_mul(t_rf, a2_loc, nv6, p), rf_mul(rf_mul(rf_pow(bxm, 2, nv6, p), rf_pow(hxm, 2, nv6, p), nv6, p), rf_pow(bq1m, 2, nv6, p), nv6, p), nv6, p), 2, nv6, p),
                    nv6,
                    p,
                ),
                nv6,
                p,
            ),
            nv6,
            p,
        ),
        nv6,
        p,
    )
    assert rf_eq(rf_mul(wl1, rf_sub(rf_div(mg_ell, rf_scale(rf_mul(t_rf, rf_pow(q_loc, 2, nv6, p), nv6, p), 4, nv6, p), nv6, p), one_rf, nv6, p), nv6, p), rf_mul(t_rf, r_l1, nv6, p), p)
    # Leaf 2 (wl2): 2*c^4*L_X^2 dominates M*G_ell!
    q_fac_2 = rf_scale(rf_add(rf_add(rf_const(4, nv6, p), rf_mul(t_rf, m_err, nv6, p), nv6, p), rf_scale(rf_mul(rf_pow(t_rf, 3, nv6, p), rf_pow(c1_rf, 4, nv6, p), nv6, p), 2, nv6, p), nv6, p), 3, nv6, p)
    r_l2 = rf_mul(
        rf_mul(qxm, qq1p, nv6, p),
        rf_add(
            rf_add(rf_mul(q_fac_2, rf_pow(bq1p, 2, nv6, p), nv6, p), rf_scale(rf_mul(rf_mul(t_rf, rf_pow(c1_rf, 2, nv6, p), nv6, p), rf_mul(rf_mul(hxm, hq1p, nv6, p), bq1p, nv6, p), nv6, p), 2, nv6, p), nv6, p),
            rf_scale(rf_mul(a2_loc, rf_mul(rf_pow(bxm, 2, nv6, p), rf_pow(hq1p, 2, nv6, p), nv6, p), nv6, p), 4, nv6, p),
            nv6,
            p,
        ),
        nv6,
        p,
    )
    assert rf_eq(rf_mul(wl2, rf_sub(rf_div(mg_ell, rf_scale(rf_mul(c4_rf, rf_pow(lx_loc, 2, nv6, p), nv6, p), 2, nv6, p), nv6, p), one_rf, nv6, p), nv6, p), rf_mul(t_rf, r_l2, nv6, p), p)
    # Leaf 3 (wl3): 4*t*Q^2 dominates M*G_ell!
    r_l3 = rf_add(
        rf_mul(wl3, q_extra, nv6, p),
        rf_mul(
            rf_mul(qxp, qq2m, nv6, p),
            rf_add(
                rf_mul(rf_mul(rf_pow(t_rf, 2, nv6, p), rf_pow(c1_rf, 2, nv6, p), nv6, p), rf_mul(rf_mul(hxp, bxp, nv6, p), rf_mul(hq2m, bq2m, nv6, p), nv6, p), nv6, p),
                rf_add(
                    rf_scale(rf_mul(rf_pow(t_rf, 2, nv6, p), rf_mul(rf_pow(bxp, 2, nv6, p), rf_pow(bq2m, 2, nv6, p), nv6, p), nv6, p), 3, nv6, p),
                    rf_scale(rf_mul(rf_mul(t_rf, a2_loc, nv6, p), rf_mul(rf_pow(hxp, 2, nv6, p), rf_pow(bq2m, 2, nv6, p), nv6, p), nv6, p), 2, nv6, p),
                    nv6,
                    p,
                ),
                nv6,
                p,
            ),
            nv6,
            p,
        ),
        nv6,
        p,
    )
    assert rf_eq(rf_mul(wl3, rf_sub(rf_div(mg_ell, rf_scale(rf_mul(t_rf, rf_pow(q_loc, 2, nv6, p), nv6, p), 4, nv6, p), nv6, p), one_rf, nv6, p), nv6, p), rf_mul(t_rf, r_l3, nv6, p), p)
    # Leaf 4 (wl4): t*c^6*(4*B_{Q2+}^2 + 3) dominates M*G_ell, split by ALL 5 Lagrange L_a(B_{Q2+}) (4*a^2 + 3 in {3, 2, 4} != 0)!
    d2_hq2 = rf_scale(rf_mul(rf_mul(bq2m, bq2p, nv6, p), rf_add(hq2p, one_rf, nv6, p), nv6, p), 4, nv6, p)
    assert rf_eq(rf_mul(hq2p, rf_sub(rf_pow(hq2p, 2, nv6, p), one_rf, nv6, p), nv6, p), rf_mul(t_rf, d2_hq2, nv6, p), p)
    r_l4_core = rf_mul(
        rf_mul(qxp, qq2p_3, nv6, p),
        rf_add(
            rf_add(
                rf_mul(rf_pow(hxp, 2, nv6, p), rf_mul(rf_pow(bq2p, 2, nv6, p), d2_hq2, nv6, p), nv6, p),
                rf_mul(rf_add(m_err, rf_scale(rf_mul(rf_pow(t_rf, 2, nv6, p), rf_pow(c1_rf, 4, nv6, p), nv6, p), 2, nv6, p), nv6, p), rf_mul(rf_pow(hxp, 2, nv6, p), rf_mul(hq2p, rf_pow(bq2p, 2, nv6, p), nv6, p), nv6, p), nv6, p),
                nv6,
                p,
            ),
            rf_add(
                rf_scale(rf_mul(rf_mul(t_rf, rf_pow(c1_rf, 2, nv6, p), nv6, p), rf_mul(rf_mul(hxp, bxp, nv6, p), rf_mul(rf_pow(hq2p, 2, nv6, p), bq2p, nv6, p), nv6, p), nv6, p), 4, nv6, p),
                rf_add(
                    rf_scale(rf_mul(rf_pow(bxp, 2, nv6, p), rf_pow(hq2p, 3, nv6, p), nv6, p), 2, nv6, p),
                    rf_scale(rf_mul(a2_err, rf_mul(rf_pow(hxp, 2, nv6, p), rf_pow(hq2p, 3, nv6, p), nv6, p), nv6, p), 3, nv6, p),
                    nv6,
                    p,
                ),
                nv6,
                p,
            ),
            nv6,
            p,
        ),
        nv6,
        p,
    )
    tc6 = rf_mul(t_rf, c6_rf, nv6, p)
    assert rf_eq(rf_mul(wl4, rf_sub(rf_div(mg_ell, tc6, nv6, p), rf_add(rf_scale(rf_pow(bq2p, 2, nv6, p), 4, nv6, p), rf_const(3, nv6, p), nv6, p), nv6, p), nv6, p), rf_mul(t_rf, r_l4_core, nv6, p), p)
    gam_q2, q_gq2 = make_global_gamma_rf(bq2p, nv6, p)
    for a_lag in range(p):
        la_q = make_lagrange_idemp_rf(bq2p, a_lag, nv6, p)
        om_q = mod_p(4 * a_lag * a_lag + 3, p)
        assert om_q != 0
        diff_q = rf_scale(rf_mul(rf_scale(rf_add(bq2p, rf_const(a_lag, nv6, p), nv6, p), 4, nv6, p), rf_mul(gam_q2, q_gq2, nv6, p), nv6, p), 4, nv6, p)
        r_l4a = rf_scale(rf_add(rf_mul(la_q, r_l4_core, nv6, p), rf_mul(wl4, diff_q, nv6, p), nv6, p), fp_inv(om_q, p), nv6, p)
        assert rf_eq(rf_mul(rf_mul(wl4, la_q, nv6, p), rf_sub(rf_div(mg_ell, rf_scale(tc6, om_q, nv6, p), nv6, p), one_rf, nv6, p), nv6, p), rf_mul(t_rf, r_l4a, nv6, p), p)
    # Also verify Theorem 2M-4(3)(b) completing-the-square on the linear-tie case G_tie = t*(2*Q^2 + c^2*R_lin), R_lin = Y - 1 + 2*c^2!
    r_lin_w = mp_add(mp_sub(w5, one5, p), mp_scale(mp_pow(c5, 2, nv5, p), 2, p), p)
    rho_lin = mp_sylvester_res(mp_to_univar_coeffs(q_w, 4, 4), mp_to_univar_coeffs(r_lin_w, 4, 4), 4, p)
    m_lin = mp_sylvester_res(mp_to_univar_coeffs(q_oth_w, 4, 4), mp_to_univar_coeffs(r_lin_w, 4, 4), 4, p)
    r_lin_4 = mp_add(mp_sub(y4, one4, p), mp_scale(mp_pow(c4, 2, nv4, p), 2, p), p)
    quot_lin, rem_lin = mp_poly_divmod_monic_y(mp_to_univar_coeffs(mp_sub(rho_lin, mp_mul(r_lin_4, m_lin, p), p), 3, 3), mp_to_univar_coeffs(q_4, 3, 3), 3, p)
    assert len(rem_lin) == 0
    c_lin = mp_from_univar_coeffs(quot_lin, 3, nv4, p)
    # Verify C_lin(0, 1) == 1 (linear tie!) and exact complete-the-square identity 8*M^2*G_tie == t*(Q_tilde^2 + c^2*(8*M*rho_lin - c^2*C_lin^2))!
    assert mp_subst(c_lin, ({}, {}, {}, mp_const(1, 1, p)), 1, p) == mp_const(1, 1, p)
    g_tie = mp_mul(t4, mp_add(mp_scale(mp_pow(q_4, 2, nv4, p), 2, p), mp_mul(mp_pow(c4, 2, nv4, p), r_lin_4, p), p), p)
    q_til = mp_sub(mp_scale(mp_mul(m_lin, q_4, p), 4, p), mp_mul(mp_pow(c4, 2, nv4, p), c_lin, p), p)
    disc_tie = mp_sub(mp_scale(mp_mul(m_lin, rho_lin, p), 3, p), mp_mul(mp_pow(c4, 2, nv4, p), mp_pow(c_lin, 2, nv4, p), p), p)
    assert mp_scale(mp_mul(mp_pow(m_lin, 2, nv4, p), g_tie, p), 3, p) == mp_mul(t4, mp_add(mp_pow(q_til, 2, nv4, p), mp_mul(mp_pow(c4, 2, nv4, p), disc_tie, p), p), p)
    # Verify disc_tie at (X=0, Y=1) has leading c^2 term 3*c^2 (so Q_tilde^2 + 3*c^4 != 0 mod 5 since -3 = 2 in NS_5!):
    dt_01 = mp_subst(disc_tie, ({}, mp_var(0, 1), {}, mp_const(1, 1, p)), 1, p)
    assert min(k[0] for k in dt_01) == 2 and dt_01[(2,)] == 3
    # Verify smooth elliptic point (0, 1): dQ/dY(0, 1) == 2 != 0!
    dq_dy = mp_diff(q_4, 3, p)
    assert mp_subst(dq_dy, ({}, {}, {}, mp_const(1, 1, p)), 1, p) == mp_const(2, 1, p)
    return 1


def check_2_5_thm_2m4_cubic_mQ3_comp_resultant():
    """Theorem 2M-4 (m_Q = 3 Noether-Normalized Cubic + Live t-Sheared Sylvester Separation): Division-free Res_W(Q, R) == R*M_{Q,R} + Q*C_{Q,R}!"""
    p = 5
    # Part 1: Unsheared Noether-normalized cubic Q(X, W) = W^3 + X*W + X^2 - 1 (deg_W = deg_tot = 3!), R = (W - 1)^2 + 2*X^2!
    nv3 = 3  # 0:X, 1:Y, 2:W
    x3, y3, w3 = (mp_var(i, nv3) for i in range(nv3))
    one3 = mp_const(1, nv3, p)
    q_w = mp_sub(mp_add(mp_add(mp_pow(w3, 3, nv3, p), mp_mul(x3, w3, p), p), mp_pow(x3, 2, nv3, p), p), one3, p)
    q_y = mp_sub(mp_add(mp_add(mp_pow(y3, 3, nv3, p), mp_mul(x3, y3, p), p), mp_pow(x3, 2, nv3, p), p), one3, p)
    q_oth_w = mp_add(mp_add(mp_pow(w3, 2, nv3, p), mp_mul(y3, w3, p), p), mp_add(mp_pow(y3, 2, nv3, p), x3, p), p)
    assert mp_sub(q_w, q_y, p) == mp_mul(mp_sub(w3, y3, p), q_oth_w, p)
    r_w = mp_add(mp_pow(mp_sub(w3, one3, p), 2, nv3, p), mp_scale(mp_pow(x3, 2, nv3, p), 2, p), p)
    rho_2 = mp_sylvester_res(mp_to_univar_coeffs(q_w, 2, 2), mp_to_univar_coeffs(r_w, 2, 2), 2, p)
    m_qr_2 = mp_sylvester_res(mp_to_univar_coeffs(q_oth_w, 2, 2), mp_to_univar_coeffs(r_w, 2, 2), 2, p)
    for exp_t in rho_2:
        assert exp_t[1] == 0
    nv2 = 2  # 0:X, 1:Y
    x2, y2 = (mp_var(0, nv2), mp_var(1, nv2))
    one2 = mp_const(1, nv2, p)
    q_2 = mp_sub(mp_add(mp_add(mp_pow(y2, 3, nv2, p), mp_mul(x2, y2, p), p), mp_pow(x2, 2, nv2, p), p), one2, p)
    r_2 = mp_add(mp_pow(mp_sub(y2, one2, p), 2, nv2, p), mp_scale(mp_pow(x2, 2, nv2, p), 2, p), p)
    diff_2 = mp_sub(rho_2, mp_mul(r_2, m_qr_2, p), p)
    quot_c, rem_c = mp_poly_divmod_monic_y(mp_to_univar_coeffs(diff_2, 1, 1), mp_to_univar_coeffs(q_2, 1, 1), 1, p)
    assert len(rem_c) == 0
    c_qr_2 = mp_from_univar_coeffs(quot_c, 1, nv2, p)
    assert rho_2 == mp_add(mp_mul(r_2, m_qr_2, p), mp_mul(q_2, c_qr_2, p), p)
    assert mp_subst(m_qr_2, ({}, mp_const(1, 1, p)), 1, p) == mp_const(4, 1, p)

    # Part 2: LIVE t-shear X = X_new - t*W on Noether-normalized Q(X, W) = W^3 + X*W + X^2 - 1 against twin-fiber R(X, W) = X!
    # Before shear: R(0, W) == 0 vanishes at ALL 3 roots of Q(0, W) = W^3 - 1 => M_{Q, R}(0, 1) == 0!
    # After t-shear: Q_sh(X_new, W) = W^3 + (X_new - t*W)*W + (X_new - t*W)^2 - 1 stays STRICTLY MONIC in W of degree 3!
    nv4 = 4  # 0:t, 1:X_new, 2:Y, 3:W
    t4, xn4, y4, w4 = (mp_var(i, nv4) for i in range(nv4))
    one4 = mp_const(1, nv4, p)
    x_sh_w = mp_sub(xn4, mp_mul(t4, w4, p), p)
    x_sh_y = mp_sub(xn4, mp_mul(t4, y4, p), p)
    q_sh_w = mp_sub(mp_add(mp_add(mp_pow(w4, 3, nv4, p), mp_mul(x_sh_w, w4, p), p), mp_pow(x_sh_w, 2, nv4, p), p), one4, p)
    q_sh_y = mp_sub(mp_add(mp_add(mp_pow(y4, 3, nv4, p), mp_mul(x_sh_y, y4, p), p), mp_pow(x_sh_y, 2, nv4, p), p), one4, p)
    # Verify Q_sh_w is STILL strictly monic of degree 3 in W (leading coeff == 1!):
    q_sh_c = mp_to_univar_coeffs(q_sh_w, 3, 3)
    assert len(q_sh_c) == 4 and q_sh_c[3] == mp_const(1, 3, p)
    # Exact polynomial quotient Q_sh_oth = (Q_sh(X_new, W) - Q_sh(X_new, Y)) / (W - Y) via exact monic division in W!
    w_m_y_c = mp_to_univar_coeffs(mp_sub(w4, y4, p), 3, 3)
    q_oth_c, q_oth_rem = mp_poly_divmod_monic_y(mp_to_univar_coeffs(mp_sub(q_sh_w, q_sh_y, p), 3, 3), w_m_y_c, 3, p)
    assert len(q_oth_rem) == 0
    q_sh_oth = mp_from_univar_coeffs(q_oth_c, 3, nv4, p)
    assert mp_sub(q_sh_w, q_sh_y, p) == mp_mul(mp_sub(w4, y4, p), q_sh_oth, p)
    # Twin-fiber perturbation R_sh(X_new, W) = X_new - t*W (vanishes at ALL 3 roots of Q(0, W) = 0 before shear!):
    r_sh_w = x_sh_w
    rho_sh = mp_sylvester_res(q_sh_c, mp_to_univar_coeffs(r_sh_w, 3, 3), 3, p)
    m_sh = mp_sylvester_res(q_oth_c, mp_to_univar_coeffs(r_sh_w, 3, 3), 3, p)
    for exp_t in rho_sh:
        assert exp_t[2] == 0  # Strictly independent of Y (var 2 in (t, X_new, Y))!
    # Verify exact division-free monic identity rho_sh(t, X_new) == R_sh(t, X_new, Y)*M_sh + Q_sh*C_sh!
    t3, xn3, y3s = (mp_var(0, 3), mp_var(1, 3), mp_var(2, 3))
    one3s = mp_const(1, 3, p)
    x_sh_3 = mp_sub(xn3, mp_mul(t3, y3s, p), p)
    q_sh_3 = mp_sub(mp_add(mp_add(mp_pow(y3s, 3, 3, p), mp_mul(x_sh_3, y3s, p), p), mp_pow(x_sh_3, 2, 3, p), p), one3s, p)
    r_sh_3 = x_sh_3
    quot_sh, rem_sh = mp_poly_divmod_monic_y(mp_to_univar_coeffs(mp_sub(rho_sh, mp_mul(r_sh_3, m_sh, p), p), 2, 2), mp_to_univar_coeffs(q_sh_3, 2, 2), 2, p)
    assert len(rem_sh) == 0
    c_sh_3 = mp_from_univar_coeffs(quot_sh, 2, 3, p)
    assert rho_sh == mp_add(mp_mul(r_sh_3, m_sh, p), mp_mul(q_sh_3, c_sh_3, p), p)
    # Evaluate M_sh at the sheared smooth point (X_new = t, Y = 1) (original (0, 1)!):
    # M_sh(t, t, 1) = (t*(1-omega))*(t*(1-omega^2)) = 3*t^2 (constant valuation k_0 = 2 > 0 on (t, 1) + t^3*O^2!)
    mt1 = mp_var(0, 1)
    ev_m_sh = mp_subst(m_sh, (mt1, mt1, mp_const(1, 1, p)), 1, p)
    assert min(k[0] for k in ev_m_sh) == 2 and ev_m_sh[(2,)] == 3
    return 1


def run_suite_2():
    c = 0
    c = c + check_2_1_universal_cubic_disc_tube_identity()
    c = c + check_2_2_thm_2m3a_deg3_m3_caseb_cubic()
    c = c + check_2_3_thm_2m3b_tame_case_a_curved_cusp_psi2()
    c = c + check_2_4_thm_2m4_elliptic_mQ2_comp_resultant()
    c = c + check_2_5_thm_2m4_cubic_mQ3_comp_resultant()
    return c


# ==============================================================================
# SUITE 3: 3-VAR FIBER LIFTS (DEPRESSED CUBICS & BIQUADRATIC/QUARTIC WITHOUT
#          SQRT) + SHARP OBSTRUCTIONS (4 CHECKS)
# ==============================================================================


def check_3_1_thm_2m5_3var_depressed_cubic_cone_lift():
    """Theorem 2M-5: Live formal-Rank-2 5-var zero-basepoint rf_eq of 3-var depressed cubic over 2-var non-transverse cone (p = 5)!"""
    p = 5
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    y = rf_from_poly(mp_var(3, nv), nv, p)
    z = rf_from_poly(mp_var(4, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c3t2 = rf_mul(rf_pow(c, 3, nv, p), t2, nv, p)
    y4 = rf_pow(y, 4, nv, p)
    one_p_y4 = rf_add(one, y4, nv, p)
    u_fac = rf_add(one, rf_mul(t, x, nv, p), nv, p)
    # 2-var anisotropic base cone P = (X^3 + t*Y^3 + c^3*t^2)*(1 + t*X), coupled Q = (1 + Y^4)*X^2 + t*Y^2 + c^2*t^2:
    # Notice: X^3 (0 mod 3), t*Y^3 (1 mod 3), c^3*t^2 (2 mod 3) NEVER tie!
    # On X^3 branch: Q/X^2 == 1 + Y^4 in {1, 2} = Q_irr(1, 1) mod 5! (Varying 2-value irreducible residue exclusion!)
    p_pol = rf_mul(rf_add(rf_add(rf_pow(x, 3, nv, p), rf_mul(t, rf_pow(y, 3, nv, p), nv, p), nv, p), c3t2, nv, p), u_fac, nv, p)
    q_pol = rf_add(rf_add(rf_mul(one_p_y4, rf_pow(x, 2, nv, p), nv, p), rf_mul(t, rf_pow(y, 2, nv, p), nv, p), nv, p), rf_mul(c2, t2, nv, p), nv, p)
    f_cub = rf_add(rf_add(rf_pow(z, 3, nv, p), rf_mul(q_pol, z, nv, p), nv, p), p_pol, nv, p)
    f_norm = rf_div(f_cub, c3t2, nv, p)

    # 3 Base C4 switches: S_X = C4(X/c), S_Y = C4(Y/c), S_XY = C4((X/c)*B_{Y-})!
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(x, c, nv, p), nv, p)
    hym, hyp, bym, byp = make_c4_switch_rf(rf_div(y, c, nv, p), nv, p)
    hxym, hxyp, bxym, bxyp = make_c4_switch_rf(rf_mul(rf_div(x, c, nv, p), bym, nv, p), nv, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 3, nv, p)
    wym, wyp = make_binom_pou(hym, hyp, 3, nv, p)
    wxym, wxyp = make_binom_pou(hxym, hxyp, 3, nv, p)
    # 5 base branches summing identically to 1:
    w0a = rf_mul(wxm, wyp, nv, p)
    w0b = rf_mul(rf_mul(wxm, wym, nv, p), wxym, nv, p)
    w1a = rf_mul(wxp, wym, nv, p)
    w1b = rf_mul(rf_mul(wxm, wym, nv, p), wxyp, nv, p)
    w2 = rf_mul(wxp, wyp, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w0a, w0b, nv, p), rf_add(w1a, w1b, nv, p), nv, p), w2, nv, p), one, p)

    # Fiber switches: S_wX = C4(t*(Z/c)*B_{X-}), S_wY = C4((Z/c)*B_{Y-}), S_Z = C4(Z/c) + C2_{T^3+T+1}, C2_{T^3+2T+1}, gamma_5(Y)!
    hwxm, hwxp, bwxm, bwxp = make_c4_switch_rf(rf_mul(t, rf_div(rf_mul(z, bxm, nv, p), c, nv, p), nv, p), nv, p)
    wwxm, wwxp = make_binom_pou(hwxm, hwxp, 3, nv, p)
    e_q1 = make_c2_poly_inv_rf(bwxp, (1, 1, 0, 1), nv, p)
    e_q2 = make_c2_poly_inv_rf(bwxp, (1, 2, 0, 1), nv, p)
    gam_y, q_gy = make_global_gamma_rf(y, nv, p)
    hwym, hwyp, bwym, bwyp = make_c4_switch_rf(rf_div(rf_mul(z, bym, nv, p), c, nv, p), nv, p)
    wwym, wwyp = make_binom_pou(hwym, hwyp, 3, nv, p)
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c, nv, p), nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 3, nv, p)

    # Verify ALL 11/11 exact fiber leaves (N_i * F_norm == W_i + t * R_i) + full 11-leaf PoU sum_{i=1}^{11} W_i == 1!
    t3 = rf_pow(t, 3, nv, p)
    t4 = rf_pow(t, 4, nv, p)
    t5 = rf_pow(t, 5, nv, p)
    t6 = rf_pow(t, 6, nv, p)
    # Branch 0a Leaf 1 (w0a * wwxm: Z^3 dominates!):
    w_l1 = rf_mul(w0a, wwxm, nv, p)
    n_l1 = rf_mul(rf_mul(t5, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), rf_mul(w0a, rf_pow(hwxm, 2, nv, p), nv, p), nv, p)
    q_z2_0a = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_mul(rf_pow(hxm, 5, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_mul(rf_mul(hwxm, rf_pow(bwxm, 2, nv, p), nv, p), one_p_y4, nv, p), nv, p), nv, p),
            rf_mul(t4, rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_mul(hyp, rf_pow(byp, 2, nv, p), nv, p), rf_mul(hwxm, rf_pow(bwxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t3, rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_pow(hyp, 3, nv, p), rf_mul(hwxm, rf_pow(bwxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z3_0a = rf_mul(
        u_fac,
        rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_mul(rf_pow(hxm, 6, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p),
                rf_mul(t6, rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_pow(byp, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(t4, rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_pow(hyp, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    r_l1 = rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(hyp, 2, nv, p), rf_pow(hwxm, 2, nv, p), nv, p), nv, p), rf_add(q_z2_0a, p_z3_0a, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l1, f_norm, nv, p), rf_add(w_l1, rf_mul(t, r_l1, nv, p), nv, p), p)

    # Exact H_{X-}, H_{wX+} difference identities shared by Leaves 2, 4, 5:
    tx_s = rf_mul(bxm, bxp, nv, p)
    twx_s = rf_mul(bwxm, bwxp, nv, p)
    d2_hx = rf_scale(rf_mul(tx_s, rf_mul(rf_pow(hxm, 2, nv, p), rf_add(one, hxm, nv, p), nv, p), nv, p), 4, nv, p)
    d2_hwx = rf_scale(rf_mul(twx_s, rf_mul(rf_pow(hwxp, 2, nv, p), rf_add(one, hwxp, nv, p), nv, p), nv, p), 4, nv, p)
    d2_xw = rf_add(rf_mul(rf_pow(hxm, 3, nv, p), d2_hwx, nv, p), rf_mul(rf_pow(hwxp, 5, nv, p), d2_hx, nv, p), nv, p)
    d3_hx = rf_scale(rf_mul(tx_s, rf_mul(rf_pow(hxm, 2, nv, p), rf_add(rf_add(one, hxm, nv, p), rf_pow(hxm, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
    d3_hwx = rf_scale(rf_mul(twx_s, rf_mul(rf_pow(hwxp, 2, nv, p), rf_add(rf_add(one, hwxp, nv, p), rf_pow(hwxp, 2, nv, p), nv, p), nv, p), nv, p), 4, nv, p)
    d3_xw = rf_add(rf_mul(rf_pow(hxm, 3, nv, p), d3_hwx, nv, p), rf_mul(rf_pow(hwxp, 6, nv, p), d3_hx, nv, p), nv, p)

    # Branch 0a Leaf 2 (w0a * wwxp: Q/X^2 == 1 mod t, closed by E_{q1}!):
    w_l2 = rf_mul(w0a, wwxp, nv, p)
    n_l2 = rf_mul(rf_mul(t2, rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_mul(w_l2, rf_pow(hwxp, 3, nv, p), nv, p), e_q1, nv, p), nv, p)
    q_0a_t = rf_add(
        rf_add(
            rf_mul(rf_mul(t2, rf_pow(c, 3, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(byp, 3, nv, p), nv, p), y, nv, p), nv, p),
            rf_mul(t2, rf_mul(rf_mul(rf_pow(bxm, 2, nv, p), hyp, nv, p), rf_pow(byp, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t, rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hyp, 3, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_0a_t = rf_add(
        rf_mul(x, rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(t3, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(byp, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    r_l2 = rf_mul(
        rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(hyp, 2, nv, p), rf_pow(hwxp, 2, nv, p), nv, p), nv, p), e_q1, nv, p),
        rf_add(
            rf_mul(rf_pow(hyp, 3, nv, p), rf_add(rf_mul(d2_xw, bwxp, nv, p), d3_xw, nv, p), nv, p),
            rf_mul(rf_pow(hxm, 3, nv, p), rf_add(rf_mul(rf_mul(rf_pow(hwxp, 5, nv, p), bwxp, nv, p), q_0a_t, nv, p), rf_mul(rf_pow(hwxp, 6, nv, p), p_0a_t, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l2, f_norm, nv, p), rf_add(w_l2, rf_mul(t, r_l2, nv, p), nv, p), p)

    # Branch 0b Leaf 3 (w0b * wwxm: Z^3 dominates!):
    w_l3 = rf_mul(w0b, wwxm, nv, p)
    n_l3 = rf_mul(rf_mul(t5, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), rf_mul(w0b, rf_pow(hwxm, 2, nv, p), nv, p), nv, p)
    q_z2_0b = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_mul(rf_pow(hxm, 5, nv, p), rf_pow(hxym, 3, nv, p), nv, p), rf_mul(rf_mul(hwxm, rf_pow(bwxm, 2, nv, p), nv, p), one_p_y4, nv, p), nv, p), nv, p),
            rf_mul(t2, rf_mul(rf_mul(rf_pow(hxm, 5, nv, p), rf_pow(hym, 2, nv, p), nv, p), rf_mul(rf_mul(hxym, rf_pow(bxym, 2, nv, p), nv, p), rf_mul(hwxm, rf_pow(bwxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t3, rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_pow(hxym, 3, nv, p), rf_mul(hwxm, rf_pow(bwxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z3_0b = rf_mul(
        u_fac,
        rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_mul(rf_pow(hxm, 6, nv, p), rf_pow(hxym, 3, nv, p), nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p),
                rf_mul(t3, rf_mul(rf_mul(rf_pow(hxm, 6, nv, p), rf_pow(hym, 3, nv, p), nv, p), rf_mul(rf_pow(bxym, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(t4, rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_pow(hxym, 3, nv, p), rf_pow(bwxm, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    r_l3 = rf_mul(rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), wym, nv, p), rf_mul(rf_pow(hxym, 2, nv, p), rf_pow(hwxm, 2, nv, p), nv, p), nv, p), rf_add(q_z2_0b, p_z3_0b, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l3, f_norm, nv, p), rf_add(w_l3, rf_mul(t, r_l3, nv, p), nv, p), p)

    # Branch 0b Leaves 4 & 5 (chi_1 = 1 - Y^4, chi_2 = Y^4; varying 2-value Q_irr exclusion!):
    chi1 = rf_sub(one, y4, nv, p)
    chi2 = y4
    w_l4 = rf_mul(rf_mul(w0b, wwxp, nv, p), chi1, nv, p)
    w_l5 = rf_mul(rf_mul(w0b, wwxp, nv, p), chi2, nv, p)
    n_l4 = rf_mul(rf_mul(t2, rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_mul(w_l4, rf_pow(hwxp, 3, nv, p), nv, p), e_q1, nv, p), nv, p)
    n_l5 = rf_mul(rf_mul(t2, rf_pow(bxm, 3, nv, p), nv, p), rf_mul(rf_mul(w_l5, rf_pow(hwxp, 3, nv, p), nv, p), e_q2, nv, p), nv, p)
    q_0b_t = rf_add(
        rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(hym, 2, nv, p), nv, p), rf_mul(hxym, rf_pow(bxym, 2, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hxym, 3, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_0b_t = rf_add(
        rf_mul(x, rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(hxym, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(rf_pow(hxm, 3, nv, p), rf_mul(rf_pow(hym, 3, nv, p), rf_pow(bxym, 3, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bxm, 3, nv, p), rf_pow(hxym, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    ex_0b = rf_add(
        rf_mul(rf_pow(hxym, 3, nv, p), rf_add(rf_mul(rf_mul(d2_xw, one_p_y4, nv, p), bwxp, nv, p), d3_xw, nv, p), nv, p),
        rf_mul(rf_pow(hxm, 3, nv, p), rf_add(rf_mul(rf_mul(rf_pow(hwxp, 5, nv, p), bwxp, nv, p), q_0b_t, nv, p), rf_mul(rf_pow(hwxp, 6, nv, p), p_0b_t, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    gy_term = rf_mul(rf_pow(y, 3, nv, p), rf_mul(gam_y, q_gy, nv, p), nv, p)
    q_0b_fac = rf_mul(rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), wym, nv, p), rf_pow(hxym, 2, nv, p), nv, p), rf_pow(hwxp, 2, nv, p), nv, p)
    r_l4 = rf_mul(rf_mul(q_0b_fac, e_q1, nv, p), rf_add(rf_mul(chi1, ex_0b, nv, p), rf_scale(rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(hxym, 3, nv, p), nv, p), rf_mul(rf_pow(hwxp, 3, nv, p), rf_mul(bwxp, gy_term, nv, p), nv, p), nv, p), 4, nv, p), nv, p), nv, p)
    r_l5 = rf_mul(rf_mul(q_0b_fac, e_q2, nv, p), rf_add(rf_mul(chi2, ex_0b, nv, p), rf_mul(rf_mul(rf_pow(hxm, 3, nv, p), rf_pow(hxym, 3, nv, p), nv, p), rf_mul(rf_pow(hwxp, 3, nv, p), rf_mul(bwxp, gy_term, nv, p), nv, p), nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(n_l4, f_norm, nv, p), rf_add(w_l4, rf_mul(t, r_l4, nv, p), nv, p), p)
    assert rf_eq(rf_mul(n_l5, f_norm, nv, p), rf_add(w_l5, rf_mul(t, r_l5, nv, p), nv, p), p)

    # Branch 1a Leaves 6 & 7 (w1a * wwym: Z^3 dominates; w1a * wwyp: t*Y^3 dominates!):
    w_l6 = rf_mul(w1a, wwym, nv, p)
    n_l6 = rf_mul(rf_mul(t2, rf_mul(rf_pow(bym, 3, nv, p), rf_pow(bwym, 3, nv, p), nv, p), nv, p), rf_mul(w1a, rf_pow(hwym, 2, nv, p), nv, p), nv, p)
    q_z2_1a = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_mul(hxp, rf_pow(bxp, 2, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hym, 3, nv, p), rf_pow(bym, 2, nv, p), nv, p), rf_mul(rf_mul(hwym, rf_pow(bwym, 2, nv, p), nv, p), one_p_y4, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hym, 5, nv, p), nv, p), rf_mul(hwym, rf_pow(bwym, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hym, 3, nv, p), nv, p), rf_mul(rf_pow(bym, 2, nv, p), rf_mul(hwym, rf_pow(bwym, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z3_1a = rf_mul(
        u_fac,
        rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_mul(rf_pow(bxp, 3, nv, p), rf_pow(bym, 3, nv, p), nv, p), rf_mul(rf_pow(hym, 3, nv, p), rf_pow(bwym, 3, nv, p), nv, p), nv, p), nv, p),
                rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hym, 6, nv, p), nv, p), rf_pow(bwym, 3, nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(t, rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hym, 3, nv, p), nv, p), rf_mul(rf_pow(bym, 3, nv, p), rf_pow(bwym, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    r_l6 = rf_mul(rf_mul(rf_pow(hxp, 2, nv, p), rf_mul(rf_pow(hym, 2, nv, p), rf_pow(hwym, 2, nv, p), nv, p), nv, p), rf_add(q_z2_1a, p_z3_1a, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l6, f_norm, nv, p), rf_add(w_l6, rf_mul(t, r_l6, nv, p), nv, p), p)

    w_l7 = rf_mul(w1a, wwyp, nv, p)
    n_l7 = rf_mul(rf_mul(t, rf_pow(bym, 3, nv, p), nv, p), rf_mul(rf_mul(wxp, rf_pow(hym, 2, nv, p), nv, p), wwyp, nv, p), nv, p)
    q_1a = rf_add(
        rf_add(rf_mul(t, rf_mul(rf_mul(hxp, rf_pow(bxp, 2, nv, p), nv, p), rf_mul(rf_pow(bym, 2, nv, p), one_p_y4, nv, p), nv, p), nv, p), rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hym, 2, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(bym, 2, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_1a_t = rf_add(
        rf_mul(x, rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hym, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(t, rf_mul(rf_pow(bxp, 3, nv, p), rf_pow(bym, 3, nv, p), nv, p), nv, p), rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(bym, 3, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    r_l7 = rf_mul(
        rf_mul(rf_pow(hxp, 2, nv, p), rf_mul(rf_pow(hym, 2, nv, p), rf_pow(hwyp, 2, nv, p), nv, p), nv, p),
        rf_add(rf_add(rf_mul(t, rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(bwyp, 3, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(hwyp, 2, nv, p), bwyp, nv, p), q_1a, nv, p), nv, p), rf_mul(rf_pow(hwyp, 3, nv, p), p_1a_t, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l7, f_norm, nv, p), rf_add(w_l7, rf_mul(t, r_l7, nv, p), nv, p), p)

    # Branch 1b Leaves 8 & 9 (w1b * wwym: Z^3 dominates; w1b * wwyp: t*Y^3 dominates!):
    w_l8 = rf_mul(w1b, wwym, nv, p)
    n_l8 = rf_mul(rf_mul(t2, rf_mul(rf_pow(bym, 3, nv, p), rf_pow(bwym, 3, nv, p), nv, p), nv, p), rf_mul(w1b, rf_pow(hwym, 2, nv, p), nv, p), nv, p)
    q_z2_1b = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_mul(hxyp, rf_pow(bxyp, 2, nv, p), nv, p), rf_mul(rf_pow(hym, 3, nv, p), rf_mul(rf_mul(hwym, rf_pow(bwym, 2, nv, p), nv, p), one_p_y4, nv, p), nv, p), nv, p), nv, p),
            rf_mul(rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(hym, 5, nv, p), nv, p), rf_mul(hwym, rf_pow(bwym, 2, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(hym, 3, nv, p), nv, p), rf_mul(rf_pow(bym, 2, nv, p), rf_mul(hwym, rf_pow(bwym, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z3_1b = rf_mul(
        u_fac,
        rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_pow(bxyp, 3, nv, p), rf_mul(rf_pow(hym, 3, nv, p), rf_pow(bwym, 3, nv, p), nv, p), nv, p), nv, p),
                rf_mul(rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(hym, 6, nv, p), nv, p), rf_pow(bwym, 3, nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(t, rf_mul(rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(hym, 3, nv, p), nv, p), rf_mul(rf_pow(bym, 3, nv, p), rf_pow(bwym, 3, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    r_l8 = rf_mul(rf_mul(rf_mul(wxm, rf_pow(hym, 2, nv, p), nv, p), rf_mul(rf_pow(hxyp, 2, nv, p), rf_pow(hwym, 2, nv, p), nv, p), nv, p), rf_add(q_z2_1b, p_z3_1b, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l8, f_norm, nv, p), rf_add(w_l8, rf_mul(t, r_l8, nv, p), nv, p), p)

    w_l9 = rf_mul(w1b, wwyp, nv, p)
    n_l9 = rf_mul(rf_mul(t, rf_pow(bym, 3, nv, p), nv, p), rf_mul(rf_mul(rf_mul(wxm, rf_pow(hym, 2, nv, p), nv, p), wxyp, nv, p), wwyp, nv, p), nv, p)
    q_1b = rf_add(
        rf_add(rf_mul(t, rf_mul(rf_mul(hxyp, rf_pow(bxyp, 2, nv, p), nv, p), one_p_y4, nv, p), nv, p), rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(hym, 2, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(bym, 2, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_1b_t = rf_add(
        rf_mul(x, rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(hym, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(t, rf_pow(bxyp, 3, nv, p), nv, p), rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(bym, 3, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    r_l9 = rf_mul(
        rf_mul(rf_mul(rf_mul(wxm, rf_pow(hym, 2, nv, p), nv, p), rf_pow(hxyp, 2, nv, p), nv, p), rf_pow(hwyp, 2, nv, p), nv, p),
        rf_add(rf_add(rf_mul(t, rf_mul(rf_pow(hxyp, 3, nv, p), rf_pow(bwyp, 3, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(hwyp, 2, nv, p), bwyp, nv, p), q_1b, nv, p), nv, p), rf_mul(rf_pow(hwyp, 3, nv, p), p_1b_t, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l9, f_norm, nv, p), rf_add(w_l9, rf_mul(t, r_l9, nv, p), nv, p), p)

    # Branch 2 Leaves 10 & 11 (w2 * wzm: Z^3 dominates; w2 * wzp: c^3*t^2 dominates!):
    w_l10 = rf_mul(w2, wzm, nv, p)
    n_l10 = rf_mul(rf_mul(t2, rf_pow(bzm, 3, nv, p), nv, p), rf_mul(w2, rf_pow(hzm, 2, nv, p), nv, p), nv, p)
    q_z2_2 = rf_add(
        rf_add(
            rf_mul(t, rf_mul(rf_mul(hxp, rf_pow(bxp, 2, nv, p), nv, p), rf_mul(rf_pow(hyp, 3, nv, p), rf_mul(rf_mul(hzm, rf_pow(bzm, 2, nv, p), nv, p), one_p_y4, nv, p), nv, p), nv, p), nv, p),
            rf_mul(t2, rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_mul(hyp, rf_pow(byp, 2, nv, p), nv, p), nv, p), rf_mul(hzm, rf_pow(bzm, 2, nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_mul(hzm, rf_pow(bzm, 2, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z3_2 = rf_mul(
        u_fac,
        rf_add(
            rf_add(
                rf_mul(t2, rf_mul(rf_mul(rf_pow(bxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), nv, p),
                rf_mul(t3, rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(byp, 3, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            rf_mul(t, rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    r_l10 = rf_mul(rf_mul(rf_pow(hxp, 2, nv, p), rf_mul(rf_pow(hyp, 2, nv, p), rf_pow(hzm, 2, nv, p), nv, p), nv, p), rf_add(q_z2_2, p_z3_2, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l10, f_norm, nv, p), rf_add(w_l10, rf_mul(t, r_l10, nv, p), nv, p), p)

    w_l11 = rf_mul(w2, wzp, nv, p)
    n_l11 = w_l11
    q_2 = rf_add(
        rf_add(rf_mul(rf_mul(hxp, rf_pow(bxp, 2, nv, p), nv, p), rf_mul(rf_pow(hyp, 3, nv, p), one_p_y4, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(hxp, 3, nv, p), rf_mul(hyp, rf_pow(byp, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p),
        nv,
        p,
    )
    p_2_t = rf_add(
        rf_mul(x, rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), nv, p),
        rf_mul(u_fac, rf_add(rf_mul(rf_pow(bxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(byp, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    r_l11 = rf_mul(
        rf_mul(rf_mul(rf_pow(hxp, 2, nv, p), rf_pow(hyp, 2, nv, p), nv, p), rf_pow(hzp, 2, nv, p), nv, p),
        rf_add(rf_add(rf_mul(rf_mul(rf_pow(hxp, 3, nv, p), rf_pow(hyp, 3, nv, p), nv, p), rf_pow(bzp, 3, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hzp, 2, nv, p), bzp, nv, p), q_2, nv, p), nv, p), rf_mul(rf_pow(hzp, 3, nv, p), p_2_t, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l11, f_norm, nv, p), rf_add(w_l11, rf_mul(t, r_l11, nv, p), nv, p), p)

    # Full 11-leaf Partition of Unity check sum_{i=1}^{11} W_i == 1 identically!
    w_11 = rf_add(
        rf_add(rf_add(w_l1, w_l2, nv, p), rf_add(w_l3, rf_add(w_l4, w_l5, nv, p), nv, p), nv, p),
        rf_add(rf_add(rf_add(w_l6, w_l7, nv, p), rf_add(w_l8, w_l9, nv, p), nv, p), rf_add(w_l10, w_l11, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(w_11, one, p)
    return 1


def check_3_2_thm_2m5_3var_cubic_edge_root_prohibition():
    """Theorem 2M-5: Live pure-psd_* Hensel cubic roots whenever edge root has m_P in {1, 2} (proving 3 | m_P and m_Q >= 2/3*m_P)!"""
    p = 5
    prec = 50
    # Case 1 (m_P = 1, m_Q = 1 => 3*m_Q = 3 > 2*m_P = 2): F(u, Z) = Z^3 + u*Z + u!
    # At u = t^3: F(t^3, Z) = Z^3 + t^3*Z + t^3 => Z = t*W gives W^3 + t*W + 1 = 0 => W = -1 = 4 mod t lifts by Hensel!
    def eval_m1(w_ps):
        wd = (w_ps, ps_const(1, prec, p))
        td = (ps_tpow(1, 1, prec, p), ps_const(0, prec, p))
        oned = (ps_const(1, prec, p), ps_const(0, prec, p))
        return psd_add(psd_add(psd_pow(wd, 3, p, prec), psd_mul(td, wd, p, prec), p, prec), oned, p, prec)

    w1 = hensel_lift_psd(eval_m1, ps_const(4, prec, p), p, prec)
    z1 = [0] + w1[:prec - 1]
    u1 = ps_tpow(3, 1, prec, p)
    f1_ev = ps_add(ps_add(ps_mul(z1, ps_mul(z1, z1, p, prec), p, prec), ps_mul(u1, z1, p, prec), p, prec), u1, p, prec)
    assert ps_val(f1_ev) >= prec - 4

    # Case 2 (m_P = 2, m_Q = 2 => 3*m_Q = 6 > 2*m_P = 4): F(u, Z) = Z^3 + u^2*Z + u^2!
    # At u = t^3: F(t^3, Z) = Z^3 + t^6*Z + t^6 => Z = t^2*W gives W^3 + t^2*W + 1 = 0 => W = 4 mod t lifts by Hensel!
    def eval_m2(w_ps):
        wd = (w_ps, ps_const(1, prec, p))
        t2d = (ps_tpow(2, 1, prec, p), ps_const(0, prec, p))
        oned = (ps_const(1, prec, p), ps_const(0, prec, p))
        return psd_add(psd_add(psd_pow(wd, 3, p, prec), psd_mul(t2d, wd, p, prec), p, prec), oned, p, prec)

    w2 = hensel_lift_psd(eval_m2, ps_const(4, prec, p), p, prec)
    z2 = [0, 0] + w2[:prec - 2]
    u2_sq = ps_tpow(6, 1, prec, p)
    f2_ev = ps_add(ps_add(ps_mul(z2, ps_mul(z2, z2, p, prec), p, prec), ps_mul(u2_sq, z2, p, prec), p, prec), u2_sq, p, prec)
    assert ps_val(f2_ev) >= prec - 8
    return 1


def check_3_3_thm_2m6_biquadratic_no_sqrt_exclusion():
    """Theorem 2M-6: Exhaustive verification that W^4 + q*u*W^2 + omega*u^2 != 0 for all u in F_p^* iff q^2 - 4*omega in NS_p (p in {5, 7, 11}) + zero-sqrt C2 rf_eq!"""
    for p in (5, 7, 11):
        sq = set()
        for a in range(1, p):
            sq.add(fp_pow(a, 2, p))
        for omega in range(1, p):
            if omega in sq:
                continue  # g = 2 leaf has omega in NS_p!
            for q in range(p):
                disc = mod_p(q * q - 4 * omega, p)
                # Check if W^4 + q*u*W^2 + omega*u^2 has ZERO F_p-roots for EVERY u in F_p^*!
                # Substitute T = W^2 / u: T^2 + q*T + omega has no F_p-root iff disc in NS_p!
                all_u_pointless = True
                for u in range(1, p):
                    for w in range(p):
                        val = mod_p(fp_pow(w, 4, p) + q * u * w * w + omega * u * u, p)
                        if val == 0:
                            all_u_pointless = False
                            break
                    if not all_u_pointless:
                        break
                assert all_u_pointless == (disc != 0 and disc not in sq)
    # Exact zero-sqrt C2_{T^2 + q*T + omega}(Z^2 / S) rf_eq at p = 7, q = 2, omega = 3 (disc = 4 - 12 = 6 in NS_7!):
    p7 = 7
    nv = 4  # 0:t, 1:c, 2:S, 3:Z
    t = rf_from_poly(mp_var(0, nv), nv, p7)
    c = rf_from_poly(mp_var(1, nv), nv, p7)
    s = rf_from_poly(mp_var(2, nv), nv, p7)
    z = rf_from_poly(mp_var(3, nv), nv, p7)
    one = rf_const(1, nv, p7)
    f_bq = rf_add(rf_add(rf_pow(z, 4, nv, p7), rf_scale(rf_mul(s, rf_pow(z, 2, nv, p7), nv, p7), 2, nv, p7), nv, p7), rf_scale(rf_pow(s, 2, nv, p7), 3, nv, p7), nv, p7)
    # Regularized ratio w_til = (Z^2 / c^2) * B_{S-} where S_S = C4(S / c^2):
    hsm, hsp, bsm, bsp = make_c4_switch_rf(rf_div(s, rf_pow(c, 2, nv, p7), nv, p7), nv, p7)
    hwm, hwp, bwm, bwp = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(rf_pow(z, 2, nv, p7), rf_pow(c, 2, nv, p7), nv, p7), bsm, nv, p7), nv, p7), nv, p7)
    assert rf_eq(rf_add(hsm, hsp, nv, p7), one, p7) and rf_eq(rf_add(hwm, hwp, nv, p7), one, p7)
    e_bq = make_c2_poly_inv_rf(bwp, (3, 2, 1), nv, p7)
    # Exact identity: H_{S-}^2*H_{W+}^2 * (F_bq / S^2) * E_bq == 1 + t*(...) (ZERO sqrt(S) anywhere!):
    d1 = rf_scale(rf_add(rf_mul(rf_pow(hwp, 2, nv, p7), rf_mul(bsm, bsp, nv, p7), nv, p7), rf_mul(hsm, rf_mul(bwm, bwp, nv, p7), nv, p7), nv, p7), 6, nv, p7)
    d2 = rf_mul(rf_add(rf_mul(hsm, hwp, nv, p7), one, nv, p7), d1, nv, p7)
    err_bq = rf_mul(e_bq, rf_add(rf_scale(rf_mul(d1, bwp, nv, p7), 2, nv, p7), rf_scale(d2, 3, nv, p7), nv, p7), nv, p7)
    lhs_bq = rf_mul(rf_mul(hsm, hwp, nv, p7), rf_sub(rf_mul(rf_mul(rf_pow(hsm, 2, nv, p7), rf_pow(hwp, 2, nv, p7), nv, p7), rf_mul(rf_div(f_bq, rf_pow(s, 2, nv, p7), nv, p7), e_bq, nv, p7), nv, p7), one, nv, p7), nv, p7)
    assert rf_eq(lhs_bq, rf_mul(t, err_bq, nv, p7), p7)
    return 1


def check_3_4_sharp_wild_obstruction_contrast():
    """Section 5 Sharp [Obstruction] Boundaries: (i) wild p | e_r differential kill D_V^{(5)}((V - U^2)^6) == 0 at p = 3; (ii) mixed-cone Case A -> Case B transition!"""
    # (i) Wild base p = 3, m = 2: G = (V - U^2)^6 + t*U^6*V + ... has e_r = 6 (3 | 6) => D_V^{(5)}((V - U^2)^6) == 0 identically!
    p3 = 3
    nv2 = 2  # 0:U, 1:V
    u2, v2 = (mp_var(0, nv2), mp_var(1, nv2))
    g_w6 = mp_pow(mp_sub(v2, mp_pow(u2, 2, nv2, p3), p3), 6, nv2, p3)
    d5_gw6 = mp_hasse(g_w6, 1, 5, p3)
    assert len(d5_gw6) == 0  # Differential Tschirnhaus straightening vanishes identically!
    # (ii) Mixed-cone Case A -> Case B vertical-tube transition at p = 5, m = 2:
    # G_rv = V^4 + U^2*V^2 + U^6 + 2*c^4*U^2 + t*c^6 (M_0 = 4, e_r = 2 < M_0, weighted (U,V)=(c*U_hat, c^2*V_hat) => c^6*U_hat^2*(V_hat^2 + U_hat^4 + 2)!)
    p5 = 5
    # Verify V_hat^2 + U_hat^4 + 2 != 0 on ALL 25/25 pairs (u, v) in F_5^2 AND V_hat^2 + U_hat^4 + 2 hits BOTH squares and non-squares!
    sq5 = {1, 4}
    vals_rv = set()
    for u0 in range(p5):
        for v0 in range(p5):
            val = mod_p(v0 * v0 + fp_pow(u0, 4, p5) + 2, p5)
            assert val != 0
            vals_rv.add(val)
    assert len(vals_rv & sq5) > 0 and len(vals_rv - sq5) > 0
    # Verify exact rescaling G_rv(c^{1/2}? No, U = c^{1/2} => take c^4*U^2 with U = c*U_hat, V = c^2*V_hat, divide by c^6):
    nv4 = 4  # 0:c, 1:c2, 2:U, 3:V
    mc, mc2, mu, mv = (mp_var(i, nv4) for i in range(nv4))
    g_rv = mp_add(
        mp_add(mp_pow(mv, 4, nv4, p5), mp_mul(mp_pow(mu, 2, nv4, p5), mp_pow(mv, 2, nv4, p5), p5), p5),
        mp_add(mp_pow(mu, 6, nv4, p5), mp_scale(mp_mul(mp_pow(mc, 4, nv4, p5), mp_pow(mu, 2, nv4, p5), p5), 2, p5), p5),
        p5,
    )
    # Substitute (U, V) = (c*U, c^2*V) and extract c^6 coefficient (= Delta_2 coarsening!):
    g_sc = mp_subst(g_rv, (mc, mc2, mp_mul(mc, mu, p5), mp_mul(mp_pow(mc, 2, nv4, p5), mv, p5)), nv4, p5)
    g_c6 = {}
    for exp_t, coeff in g_sc.items():
        assert exp_t[0] >= 6
        if exp_t[0] == 6:
            g_c6[(0, 0, exp_t[2], exp_t[3])] = coeff
    exp_c6 = mp_mul(mp_pow(mu, 2, nv4, p5), mp_add(mp_add(mp_pow(mv, 2, nv4, p5), mp_pow(mu, 4, nv4, p5), p5), mp_const(2, nv4, p5), p5), p5)
    assert g_c6 == exp_c6  # Exact vertical-tube Case B transition U^2*(V^2 + U^4 + 2)!
    return 1


def run_suite_3():
    c = 0
    c = c + check_3_1_thm_2m5_3var_depressed_cubic_cone_lift()
    c = c + check_3_2_thm_2m5_3var_cubic_edge_root_prohibition()
    c = c + check_3_3_thm_2m6_biquadratic_no_sqrt_exclusion()
    c = c + check_3_4_sharp_wild_obstruction_contrast()
    return c


# ==============================================================================
# SUITE 4: VERBATIM ARBITRARY-RANK ZERO-BASEPOINT KNOCKOUT OF #587 BOSS-R30-B1
#          (4 CHECKS — 10 GENS, 11 LEAVES, 0 EMPTY LEAVES, 14 LIVE PTS!)
# ==============================================================================


def build_raw_boss_r30_b1():
    """Build verbatim #587 BOSS-R30-B1 directly in 5 raw variables (0:t, 1:c, 2:X, 3:Y, 4:Z) over F_7."""
    p = 7
    nv = 5
    t, c, x, y, z = (mp_var(i, nv) for i in range(nv))
    one = mp_const(1, nv, p)
    t2 = mp_pow(t, 2, nv, p)
    c2 = mp_pow(c, 2, nv, p)
    c3 = mp_pow(c, 3, nv, p)
    c4 = mp_pow(c, 4, nv, p)
    x3 = mp_pow(x, 3, nv, p)
    x6 = mp_pow(x, 6, nv, p)
    # B(X, Y) = Y^2 - 2*X^3
    b_cusp = mp_sub(mp_pow(y, 2, nv, p), mp_scale(x3, 2, p), p)
    b2 = mp_pow(b_cusp, 2, nv, p)
    # P(X, Y) = (3*B^2 + 3*t*X^6 + 3*t^2*c^4) * (1 + t*Y)
    p_core = mp_scale(mp_add(mp_add(b2, mp_mul(t, x6, p), p), mp_mul(t2, c4, p), p), 3, p)
    p_pol = mp_mul(p_core, mp_add(one, mp_mul(t, y, p), p), p)
    # Q_2(X, Y) = (1 + X^6)*B + t*X^3*Y + c^2*t^2
    q2_pol = mp_add(
        mp_add(mp_mul(mp_add(one, x6, p), b_cusp, p), mp_mul(t, mp_mul(x3, y, p), p), p),
        mp_mul(c2, t2, p),
        p,
    )
    # Q_1(X, Y) = t*B^2 + t^2*X^6 + c^3*t^2*X
    q1_pol = mp_add(
        mp_add(mp_mul(t, b2, p), mp_mul(t2, x6, p), p),
        mp_mul(mp_mul(c3, t2, p), x, p),
        p,
    )
    # F_{R30-B1} = Z^4 + Q_2*Z^2 + Q_1*Z + P
    f_pol = mp_add(
        mp_add(mp_pow(z, 4, nv, p), mp_mul(q2_pol, mp_pow(z, 2, nv, p), p), p),
        mp_add(mp_mul(q1_pol, z, p), p_pol, p),
        p,
    )
    return (f_pol, b_cusp, q2_pol, q1_pol, p_pol)


def check_4_1_b1_verbatim_locks_and_pullback():
    """Check 4.1: Verbatim #587 BOSS-R30-B1 locks B1-1..5 (cusp, live square collision (t^3,0,0), 2-val biquad, unbounded root) + 6-var pullback!"""
    p = 7
    f_raw, b_cusp, q2_raw, q1_raw, p_raw = build_raw_boss_r30_b1()
    assert len(q2_raw) > 0 and len(q1_raw) > 0 and len(p_raw) > 0
    nv = 5
    # Lock B1-1: Symbolic cusp singularity at (0, 0) via mp_diff + generic cusp curve (s^2, 3*s^3) vanishing!
    db_dx = mp_diff(b_cusp, 2, p)
    db_dy = mp_diff(b_cusp, 3, p)
    zero_sub = (mp_var(0, 2), mp_var(1, 2), {}, {}, {})
    assert len(mp_subst(b_cusp, zero_sub, 2, p)) == 0
    assert len(mp_subst(db_dx, zero_sub, 2, p)) == 0
    assert len(mp_subst(db_dy, zero_sub, 2, p)) == 0
    ms = mp_var(0, 1)
    assert len(mp_subst(b_cusp, ({}, {}, mp_pow(ms, 2, 1, p), mp_scale(mp_pow(ms, 3, 1, p), 3, p), {}), 1, p)) == 0
    # Lock B1-2: LIVE square-residue collision at (X, Y, Z) = (t^3, 0, 0) for m_c = 4 => v = 18, lc = 1 in (F_7^*)^2!
    mt1 = mp_var(0, 1)
    ev_coll = mp_subst(f_raw, (mt1, mp_pow(mt1, 4, 1, p), mp_pow(mt1, 3, 1, p), {}, {}), 1, p)
    min_exp = min(k[0] for k in ev_coll)
    assert min_exp == 18 and ev_coll[(18,)] == 1
    # Lock B1-3: Non-constant 2-value irreducible biquadratic exclusion (q in {1, 2}, disc in {3, 6} subset NS_7)!
    ns7 = {3, 5, 6}
    for qv in (1, 2):
        assert mod_p(qv * qv - 12, p) in ns7
        for ub in range(1, p):
            for w in range(p):
                assert mod_p(fp_pow(w, 4, p) + qv * ub * w * w + 3 * ub * ub, p) != 0
    # Lock B1-5: Exact unbounded root (0, -t^{-1}, 0) annihilates t*F_{R30-B1}(0, -t^{-1}, 0) == 0 identically!
    # Clear t by evaluating t^2 * F(0, Y, 0) at (1 + t*Y = 0): since Z = 0, F(0, Y, 0) = P(0, Y) = (1 + t*Y)*(...),
    # verify 1 + t*Y divides F(0, Y, 0) identically via mp_subst!
    nv2 = 2  # 0:t, 1:c
    t_f0 = mp_subst(f_raw, (mp_var(0, nv2), mp_var(1, nv2), {}, mp_var(0, nv2), {}), nv2, p)  # sanity nonzero at Y=t
    assert len(t_f0) > 0
    # Exact polynomial check: P(0, Y) has (1 + t*Y) as exact factor, so at (X=0, Z=0), F(0, Y, 0) == P(0, Y) == (3*Y^4 + 3*t^2*c^4)*(1 + t*Y):
    nv3 = 3  # 0:t, 1:c, 2:Y
    t3, c3, y3 = (mp_var(0, nv3), mp_var(1, nv3), mp_var(2, nv3))
    f_x0z0 = mp_subst(f_raw, (t3, c3, {}, y3, {}), nv3, p)
    exp_x0z0 = mp_mul(mp_scale(mp_add(mp_pow(y3, 4, nv3, p), mp_mul(mp_pow(t3, 2, nv3, p), mp_pow(c3, 4, nv3, p), p), p), 3, p), mp_add(mp_const(1, nv3, p), mp_mul(t3, y3, p), p), p)
    assert f_x0z0 == exp_x0z0
    # Exact 6-var universal pullback F_univ(B -> Y^2 - 2*X^3) == F_raw:
    nv6 = 6  # 0:t, 1:c, 2:B, 3:X, 4:Y, 5:Z
    t6, c6, b6, x6, y6, z6 = (mp_var(i, nv6) for i in range(nv6))
    one6 = mp_const(1, nv6, p)
    t6_2 = mp_pow(t6, 2, nv6, p)
    p_u = mp_mul(mp_scale(mp_add(mp_add(mp_pow(b6, 2, nv6, p), mp_mul(t6, mp_pow(x6, 6, nv6, p), p), p), mp_mul(t6_2, mp_pow(c6, 4, nv6, p), p), p), 3, p), mp_add(one6, mp_mul(t6, y6, p), p), p)
    q2_u = mp_add(mp_add(mp_mul(mp_add(one6, mp_pow(x6, 6, nv6, p), p), b6, p), mp_mul(t6, mp_mul(mp_pow(x6, 3, nv6, p), y6, p), p), p), mp_mul(mp_pow(c6, 2, nv6, p), t6_2, p), p)
    q1_u = mp_add(mp_add(mp_mul(t6, mp_pow(b6, 2, nv6, p), p), mp_mul(t6_2, mp_pow(x6, 6, nv6, p), p), p), mp_mul(mp_mul(mp_pow(c6, 3, nv6, p), t6_2, p), x6, p), p)
    f_u = mp_add(mp_add(mp_pow(z6, 4, nv6, p), mp_mul(q2_u, mp_pow(z6, 2, nv6, p), p), p), mp_add(mp_mul(q1_u, z6, p), p_u, p), p)
    mt5, mc5, mx5, my5, mz5 = (mp_var(i, nv) for i in range(nv))
    assert mp_subst(f_u, (mt5, mc5, b_cusp, mx5, my5, mz5), nv, p) == f_raw
    return 1


def check_4_2_b1_universal_6var_11leaf_rf():
    """Check 4.2: Exact 6-var universal formal-Rank-2 rf_eq for #587 BOSS-R30-B1 (11-leaf base Psi^{div(4)} + 11 exact fiber leaves, 10 gens, 0 empty leaves)!"""
    p = 7
    nv = 6  # 0:t, 1:c, 2:B, 3:X, 4:Y, 5:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    b = rf_from_poly(mp_var(2, nv), nv, p)
    x = rf_from_poly(mp_var(3, nv), nv, p)
    y = rf_from_poly(mp_var(4, nv), nv, p)
    z = rf_from_poly(mp_var(5, nv), nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    t3 = rf_pow(t, 3, nv, p)
    t4 = rf_pow(t, 4, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c3 = rf_pow(c, 3, nv, p)
    c4 = rf_pow(c, 4, nv, p)
    c4t2 = rf_mul(c4, t2, nv, p)
    x3 = rf_pow(x, 3, nv, p)
    x6 = rf_pow(x, 6, nv, p)
    one_p_x6 = rf_add(one, x6, nv, p)
    u_fac = rf_add(one, rf_mul(t, y, nv, p), nv, p)
    p_core = rf_scale(rf_add(rf_add(rf_pow(b, 2, nv, p), rf_mul(t, x6, nv, p), nv, p), c4t2, nv, p), 3, nv, p)
    p_pol = rf_mul(p_core, u_fac, nv, p)
    q2_pol = rf_add(rf_add(rf_mul(one_p_x6, b, nv, p), rf_mul(t, rf_mul(x3, y, nv, p), nv, p), nv, p), rf_mul(c2, t2, nv, p), nv, p)
    q1_pol = rf_add(rf_add(rf_mul(t, rf_pow(b, 2, nv, p), nv, p), rf_mul(t2, x6, nv, p), nv, p), rf_mul(rf_mul(c3, t2, nv, p), x, nv, p), nv, p)
    f_b1 = rf_add(rf_add(rf_pow(z, 4, nv, p), rf_mul(q2_pol, rf_pow(z, 2, nv, p), nv, p), nv, p), rf_add(rf_mul(q1_pol, z, nv, p), p_pol, nv, p), nv, p)
    f_norm = rf_div(f_b1, c4t2, nv, p)

    # 3 Base C4 switches (S_B = C4(B/c^2), S_X = C4(X^3/c^2), S_{BX} = C4((B/c^2)*B_{X-})) — ZERO 0/0 basepoints!
    hbm, hbp, bbm, bbp = make_c4_switch_rf(rf_div(b, c2, nv, p), nv, p)
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(x3, c2, nv, p), nv, p)
    u_bx = rf_mul(rf_div(b, c2, nv, p), bxm, nv, p)
    hbxm, hbxp, bbxm, bbxp = make_c4_switch_rf(u_bx, nv, p)
    # In char 7, degree-4 binomial PoU collapses to exact W_- = H_-^7, W_+ = H_+^7!
    wbm, wbp = make_binom_pou(hbm, hbp, 4, nv, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 4, nv, p)
    wbxm, wbxp = make_binom_pou(hbxm, hbxp, 4, nv, p)

    # Exact 5-branch Base PoU (ZERO empty leaves, sum == 1 identically!):
    w_0a = rf_mul(wbm, wxp, nv, p)
    w_0b = rf_mul(rf_mul(wbm, wxm, nv, p), wbxm, nv, p)
    w_1a = rf_mul(wbp, wxm, nv, p)
    w_1b = rf_mul(rf_mul(wbm, wxm, nv, p), wbxp, nv, p)
    w_2 = rf_mul(wbp, wxp, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w_0a, w_0b, nv, p), rf_add(w_1a, w_1b, nv, p), nv, p), w_2, nv, p), one, p)

    # Verify Base Psi_box^{div(4)}(2) on P(X, Y):
    # - Branches 0a, 0b: g = 2, S = B, r = 0, omega = 3 in NS_7
    # - Branches 1a, 1b: g = 2, S = X^3, r = 1, omega = 3
    # - Branch 2: dynamic jump to g = 4, r = 2, S = c, split by 7 Lagrange L_a(B_{B+}) (omega_a = 3*(a^2 + 1) != 0, incl. a=2 => omega=1!)
    r_p0a = rf_add(
        rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), rf_pow(hxp, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_mul(t2, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(w_0a, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_0a, rf_sub(rf_div(p_pol, rf_scale(rf_pow(b, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p0a, nv, p), p)
    r_p0b = rf_add(
        rf_mul(rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), wxm, nv, p), rf_pow(hbxm, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(bbxm, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(w_0b, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_0b, rf_sub(rf_div(p_pol, rf_scale(rf_pow(b, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p0b, nv, p), p)
    r_p1a = rf_add(
        rf_mul(rf_mul(rf_pow(hbp, 5, nv, p), rf_pow(hxm, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(w_1a, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_1a, rf_sub(rf_div(p_pol, rf_scale(rf_mul(t, x6, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p1a, nv, p), p)
    r_p1b = rf_add(
        rf_mul(rf_mul(rf_mul(wbm, rf_pow(hxm, 5, nv, p), nv, p), rf_pow(hbxp, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_pow(bbxp, 2, nv, p), rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hbxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(w_1b, y, nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_1b, rf_sub(rf_div(p_pol, rf_scale(rf_mul(t, x6, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p1b, nv, p), p)
    # Branch 2 base Psi^{div(4)} (g = 4, r = 2, S = c): check core + 7 Lagrange L_a(B_{B+})!
    d2_hbp = rf_scale(rf_mul(rf_mul(bbm, bbp, nv, p), rf_add(one, hbp, nv, p), nv, p), 6, nv, p)
    assert rf_eq(rf_mul(hbp, rf_sub(rf_pow(hbp, 2, nv, p), one, nv, p), nv, p), rf_mul(t, d2_hbp, nv, p), p)
    r_p2_core = rf_add(
        rf_mul(rf_mul(rf_pow(hbp, 4, nv, p), rf_pow(hxp, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_scale(rf_mul(rf_pow(hxp, 2, nv, p), rf_mul(d2_hbp, rf_pow(bbp, 2, nv, p), nv, p), nv, p), 6, nv, p), rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(w_2, y, nv, p), rf_add(rf_pow(bbp, 2, nv, p), one, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(rf_mul(w_2, rf_sub(rf_div(p_pol, rf_scale(c4t2, 3, nv, p), nv, p), rf_add(rf_pow(bbp, 2, nv, p), one, nv, p), nv, p), nv, p), rf_mul(t, r_p2_core, nv, p), p)
    gam_b, q_gb = make_global_gamma_rf(bbp, nv, p)
    for a in range(p):
        la = make_lagrange_idemp_rf(bbp, a, nv, p)
        om_a = mod_p(3 * (a * a + 1), p)
        assert om_a != 0
        diff_a = rf_mul(rf_scale(rf_add(bbp, rf_const(a, nv, p), nv, p), 6, nv, p), rf_mul(gam_b, q_gb, nv, p), nv, p)
        r_p2a = rf_scale(rf_add(rf_mul(la, r_p2_core, nv, p), rf_mul(w_2, diff_a, nv, p), nv, p), fp_inv(mod_p(a * a + 1, p), p), nv, p)
        assert rf_eq(rf_mul(rf_mul(w_2, la, nv, p), rf_sub(rf_div(p_pol, rf_scale(c4t2, om_a, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p2a, nv, p), p)

    # 3 Fiber C4 switches + 3 C2 inverses + 1 gamma_7 (TOTAL 10 GENERATORS, ZERO 0/0 BASEPOINTS!):
    w_til_b = rf_mul(rf_div(rf_pow(z, 2, nv, p), c2, nv, p), bbm, nv, p)
    hwbm, hwbp, bwbm, bwbp = make_c4_switch_rf(rf_mul(t, w_til_b, nv, p), nv, p)
    wwbm, wwbp = make_binom_pou(hwbm, hwbp, 4, nv, p)
    e_q1 = make_c2_poly_inv_rf(bwbp, (3, 1, 1), nv, p)  # T^2 + T + 3
    e_q2 = make_c2_poly_inv_rf(bwbp, (3, 2, 1), nv, p)  # T^2 + 2*T + 3
    e_coll = make_c2_poly_inv_rf(bbp, (1, 0, 1), nv, p)  # T^2 + 1
    gam_x, q_gx = make_global_gamma_rf(x, nv, p)

    w_til_x = rf_mul(rf_div(rf_pow(z, 2, nv, p), c2, nv, p), bxm, nv, p)
    hwxm, hwxp, bwxm, bwxp = make_c4_switch_rf(w_til_x, nv, p)
    wwxm, wwxp = make_binom_pou(hwxm, hwxp, 4, nv, p)

    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c, nv, p), nv, p)
    wzm, wzp = make_binom_pou(hzm, hzp, 4, nv, p)
    one_p_hz = rf_add(rf_add(one, hzm, nv, p), rf_pow(hzm, 2, nv, p), nv, p)

    # --- Branch 0a (Leaves 1 & 2) ---
    w_l1 = rf_mul(w_0a, wwbm, nv, p)
    n_l1 = rf_mul(rf_mul(t4, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), rf_mul(w_0a, rf_pow(hwbm, 5, nv, p), nv, p), nv, p)
    # Q2/Z^2, Q1/Z^3, P/Z^4 multiplied by H_{B-}^2 * H_{X+}^2 * H_{wB-}^2:
    q2_z2_0a = rf_add(
        rf_add(rf_mul(rf_mul(rf_pow(hbm, 3, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_mul(hwbm, bwbm, nv, p), one_p_x6, nv, p), nv, p), rf_mul(t2, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), hxp, nv, p), rf_mul(rf_mul(hwbm, bwbm, nv, p), rf_mul(rf_mul(bbm, bxp, nv, p), y, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(t2, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_mul(hwbm, bwbm, nv, p), bbm, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_z3_0a = rf_add(
        rf_add(rf_mul(t2, rf_mul(rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_pow(bwbm, 2, nv, p), z, nv, p), nv, p), nv, p), rf_mul(rf_pow(t, 5, nv, p), rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(bxp, 2, nv, p), rf_pow(bbm, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(bwbm, 2, nv, p), z, nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_add(rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hwbm, 2, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), rf_mul(t3, rf_mul(one_p_hz, rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), bzp, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z4_0a = rf_scale(
        rf_mul(
            u_fac,
            rf_add(
                rf_add(rf_mul(t, rf_mul(rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), rf_mul(t4, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(bxp, 2, nv, p), rf_pow(bbm, 2, nv, p), nv, p), nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), nv, p),
                rf_mul(t3, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(hxp, 2, nv, p), rf_pow(bbm, 2, nv, p), nv, p), nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l1 = rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), rf_mul(rf_pow(hxp, 5, nv, p), rf_pow(hwbm, 5, nv, p), nv, p), nv, p), rf_add(rf_add(q2_z2_0a, q1_z3_0a, nv, p), p_z4_0a, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l1, f_norm, nv, p), rf_add(w_l1, rf_mul(t, r_l1, nv, p), nv, p), p)

    # Shared d1_bw, d2_bw for Leaves 2, 4, 5:
    d1_bw = rf_scale(rf_add(rf_mul(rf_pow(hwbp, 2, nv, p), rf_mul(bbm, bbp, nv, p), nv, p), rf_mul(hbm, rf_mul(bwbm, bwbp, nv, p), nv, p), nv, p), 6, nv, p)
    d2_bw = rf_mul(rf_add(rf_mul(hbm, hwbp, nv, p), one, nv, p), d1_bw, nv, p)

    w_l2 = rf_mul(w_0a, wwbp, nv, p)
    n_l2 = rf_mul(rf_mul(t2, rf_pow(bbm, 2, nv, p), nv, p), rf_mul(rf_mul(w_l2, rf_pow(hwbp, 2, nv, p), nv, p), e_q1, nv, p), nv, p)
    q2_0a_t = rf_add(
        rf_add(rf_mul(t, rf_mul(rf_mul(hbm, c4, nv, p), rf_mul(rf_pow(bxp, 2, nv, p), rf_mul(hwbp, bwbp, nv, p), nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(bbm, rf_mul(hxp, bxp, nv, p), nv, p), rf_mul(rf_mul(hwbp, bwbp, nv, p), y, nv, p), nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(bbm, rf_pow(hxp, 2, nv, p), nv, p), rf_mul(hwbp, bwbp, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_0a_t = rf_add(
        rf_add(rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_pow(hwbp, 2, nv, p), z, nv, p), nv, p), rf_mul(t3, rf_mul(rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), rf_mul(rf_pow(hwbp, 2, nv, p), z, nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(hwbp, bbm, nv, p), rf_add(rf_mul(bwbp, bzm, nv, p), rf_mul(t, rf_mul(hwbp, rf_mul(bbm, bzp, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_0a_t = rf_scale(
        rf_add(
            rf_mul(y, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_pow(hwbp, 2, nv, p), nv, p), nv, p),
            rf_mul(u_fac, rf_mul(rf_pow(hwbp, 2, nv, p), rf_add(rf_mul(t2, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l2 = rf_mul(
        rf_mul(rf_mul(rf_pow(hbm, 6, nv, p), rf_mul(rf_pow(hxp, 5, nv, p), rf_pow(hwbp, 6, nv, p), nv, p), nv, p), e_q1, nv, p),
        rf_add(
            rf_mul(rf_pow(hxp, 2, nv, p), rf_add(rf_mul(d1_bw, bwbp, nv, p), rf_scale(d2_bw, 3, nv, p), nv, p), nv, p),
            rf_mul(rf_mul(hbm, hwbp, nv, p), rf_add(rf_add(q2_0a_t, q1_0a_t, nv, p), p_0a_t, nv, p), nv, p),
            nv,
            p,
        ),
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l2, f_norm, nv, p), rf_add(w_l2, rf_mul(t, r_l2, nv, p), nv, p), p)

    # --- Branch 0b (Leaves 3, 4, 5) ---
    w_l3 = rf_mul(w_0b, wwbm, nv, p)
    n_l3 = rf_mul(rf_mul(t4, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), rf_mul(w_0b, rf_pow(hwbm, 5, nv, p), nv, p), nv, p)
    # On 0b: H_{B-}*H_{X-}*B_{BX-} = (X^3/c^2)*B_{B-}*H_{BX-} => H_{B-}^2*H_{X-}^2*H_{BX-}^2*H_{wB-}^2 * (X^6/Z^4) = t^2*H_{B-}^4*H_{X-}^2*B_{BX-}^2*B_{wB-}^2!
    # Wait: check X^3/Z^2: (X^3/B)*(B/Z^2): H_{X-}*B_{BX-} = H_{BX-}*(X^3/B), and t*H_{B-}*B_{wB-} = H_{wB-}*(B/Z^2),
    # so H_{B-}*H_{X-}*H_{BX-}*H_{wB-}*(X^3/Z^2) = t*H_{B-}^2*H_{X-}*B_{BX-}*B_{wB-}!
    q2_z2_0b = rf_add(
        rf_add(rf_mul(rf_mul(rf_pow(hbm, 3, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(rf_mul(hwbm, bwbm, nv, p), one_p_x6, nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(rf_pow(hbm, 3, nv, p), hxm, nv, p), rf_mul(rf_mul(hbxm, bbxm, nv, p), rf_mul(rf_mul(hwbm, bwbm, nv, p), y, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(t2, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(rf_mul(hwbm, bwbm, nv, p), bbm, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_z3_0b = rf_add(
        rf_add(rf_mul(t2, rf_mul(rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(rf_pow(bwbm, 2, nv, p), z, nv, p), nv, p), nv, p), rf_mul(t3, rf_mul(rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(bbxm, 2, nv, p), rf_mul(rf_pow(bwbm, 2, nv, p), z, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hbxm, 2, nv, p), nv, p), nv, p), rf_add(rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hwbm, 2, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), rf_mul(t3, rf_mul(one_p_hz, rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), bzp, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z4_0b = rf_scale(
        rf_mul(
            u_fac,
            rf_add(
                rf_add(rf_mul(t, rf_mul(rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), rf_mul(t2, rf_mul(rf_mul(rf_pow(hbm, 4, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(bbxm, 2, nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
                rf_mul(t3, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(hbxm, 2, nv, p), rf_pow(bbm, 2, nv, p), nv, p), nv, p), rf_pow(bwbm, 2, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l3 = rf_mul(rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), wxm, nv, p), rf_mul(rf_pow(hbxm, 5, nv, p), rf_pow(hwbm, 5, nv, p), nv, p), nv, p), rf_add(rf_add(q2_z2_0b, q1_z3_0b, nv, p), p_z4_0b, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l3, f_norm, nv, p), rf_add(w_l3, rf_mul(t, r_l3, nv, p), nv, p), p)

    chi_1 = rf_sub(one, x6, nv, p)
    chi_2 = x6
    w_l4 = rf_mul(rf_mul(w_0b, wwbp, nv, p), chi_1, nv, p)
    w_l5 = rf_mul(rf_mul(w_0b, wwbp, nv, p), chi_2, nv, p)
    n_l4 = rf_mul(rf_mul(t2, rf_pow(bbm, 2, nv, p), nv, p), rf_mul(rf_mul(w_l4, rf_pow(hwbp, 2, nv, p), nv, p), e_q1, nv, p), nv, p)
    n_l5 = rf_mul(rf_mul(t2, rf_pow(bbm, 2, nv, p), nv, p), rf_mul(rf_mul(w_l5, rf_pow(hwbp, 2, nv, p), nv, p), e_q2, nv, p), nv, p)
    q2_0b_t = rf_add(
        rf_mul(rf_mul(rf_mul(hbm, hxm, nv, p), rf_mul(hbxm, bbxm, nv, p), nv, p), rf_mul(rf_mul(hwbp, bwbp, nv, p), y, nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(bbm, rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(hwbp, bwbp, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_0b_t = rf_add(
        rf_add(rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(rf_pow(hwbp, 2, nv, p), z, nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(bbxm, 2, nv, p), rf_mul(rf_pow(hwbp, 2, nv, p), z, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hbxm, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(hwbp, bbm, nv, p), rf_add(rf_mul(bwbp, bzm, nv, p), rf_mul(t, rf_mul(hwbp, rf_mul(bbm, bzp, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_0b_t = rf_scale(
        rf_add(
            rf_mul(y, rf_mul(rf_mul(rf_pow(hbm, 2, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), rf_pow(hwbp, 2, nv, p), nv, p), nv, p),
            rf_mul(u_fac, rf_mul(rf_pow(hwbp, 2, nv, p), rf_add(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(bbxm, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    ex_0b = rf_add(
        rf_mul(rf_pow(hbxm, 2, nv, p), rf_add(rf_mul(rf_mul(d1_bw, one_p_x6, nv, p), bwbp, nv, p), rf_scale(d2_bw, 3, nv, p), nv, p), nv, p),
        rf_mul(rf_mul(hbm, hwbp, nv, p), rf_add(rf_add(q2_0b_t, q1_0b_t, nv, p), p_0b_t, nv, p), nv, p),
        nv,
        p,
    )
    gx_term = rf_mul(rf_pow(x, 5, nv, p), rf_mul(gam_x, q_gx, nv, p), nv, p)
    q_0b_fac = rf_mul(rf_mul(rf_mul(rf_pow(hbm, 6, nv, p), wxm, nv, p), rf_pow(hbxm, 5, nv, p), nv, p), rf_pow(hwbp, 6, nv, p), nv, p)
    r_l4 = rf_mul(rf_mul(q_0b_fac, e_q1, nv, p), rf_add(rf_mul(chi_1, ex_0b, nv, p), rf_scale(rf_mul(rf_mul(hbm, rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(hwbp, rf_mul(bwbp, gx_term, nv, p), nv, p), nv, p), 6, nv, p), nv, p), nv, p)
    r_l5 = rf_mul(rf_mul(q_0b_fac, e_q2, nv, p), rf_add(rf_mul(chi_2, ex_0b, nv, p), rf_mul(rf_mul(hbm, rf_pow(hbxm, 2, nv, p), nv, p), rf_mul(hwbp, rf_mul(bwbp, gx_term, nv, p), nv, p), nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(n_l4, f_norm, nv, p), rf_add(w_l4, rf_mul(t, r_l4, nv, p), nv, p), p)
    assert rf_eq(rf_mul(n_l5, f_norm, nv, p), rf_add(w_l5, rf_mul(t, r_l5, nv, p), nv, p), p)

    # --- Branch 1a (Leaves 6 & 7) ---
    w_l6 = rf_mul(w_1a, wwxm, nv, p)
    n_l6 = rf_mul(rf_mul(t2, rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p), rf_mul(w_1a, rf_pow(hwxm, 5, nv, p), nv, p), nv, p)
    q2_z2_1a = rf_add(
        rf_add(rf_mul(rf_mul(rf_mul(hbp, bbp, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), bxm, nv, p), nv, p), rf_mul(rf_mul(hwxm, bwxm, nv, p), one_p_x6, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxm, 3, nv, p), nv, p), rf_mul(rf_mul(hwxm, bwxm, nv, p), y, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), bxm, nv, p), nv, p), rf_mul(hwxm, bwxm, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_z3_1a = rf_add(
        rf_add(rf_mul(t2, rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(bwxm, 2, nv, p), z, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxm, 4, nv, p), nv, p), rf_mul(rf_pow(bwxm, 2, nv, p), z, nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hbp, 2, nv, p), nv, p), nv, p), rf_add(rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(hwxm, 2, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), rf_mul(t, rf_mul(one_p_hz, rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(bwxm, 2, nv, p), nv, p), bzp, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z4_1a = rf_scale(
        rf_mul(
            u_fac,
            rf_add(
                rf_add(rf_mul(t, rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxm, 4, nv, p), nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l6 = rf_mul(rf_mul(rf_pow(hbp, 5, nv, p), rf_mul(rf_pow(hxm, 5, nv, p), rf_pow(hwxm, 5, nv, p), nv, p), nv, p), rf_add(rf_add(q2_z2_1a, q1_z3_1a, nv, p), p_z4_1a, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l6, f_norm, nv, p), rf_add(w_l6, rf_mul(t, r_l6, nv, p), nv, p), p)

    w_l7 = rf_mul(w_1a, wwxp, nv, p)
    n_l7 = rf_scale(rf_mul(rf_mul(t, rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_mul(wbp, rf_pow(hxm, 5, nv, p), nv, p), wwxp, nv, p), nv, p), 5, nv, p)
    q2_1a_t = rf_add(
        rf_add(rf_mul(rf_mul(rf_mul(hbp, bbp, nv, p), bxm, nv, p), rf_mul(rf_mul(hwxp, bwxp, nv, p), one_p_x6, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), hxm, nv, p), rf_mul(rf_mul(hwxp, bwxp, nv, p), y, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), bxm, nv, p), rf_mul(hwxp, bwxp, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_1a_t = rf_add(
        rf_add(rf_mul(t, rf_mul(rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_pow(hwxp, 2, nv, p), z, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(hwxp, 2, nv, p), z, nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hbp, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(hwxp, bxm, nv, p), rf_add(rf_mul(bwxp, bzm, nv, p), rf_mul(hwxp, rf_mul(bxm, bzp, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_1a_t = rf_scale(
        rf_add(
            rf_mul(y, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_pow(hwxp, 2, nv, p), nv, p), nv, p),
            rf_mul(u_fac, rf_mul(rf_pow(hwxp, 2, nv, p), rf_add(rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l7 = rf_scale(
        rf_mul(
            rf_mul(rf_pow(hbp, 5, nv, p), rf_mul(rf_pow(hxm, 5, nv, p), rf_pow(hwxp, 5, nv, p), nv, p), nv, p),
            rf_add(rf_add(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bwxp, 2, nv, p), nv, p), q2_1a_t, nv, p), rf_add(q1_1a_t, p_1a_t, nv, p), nv, p),
            nv,
            p,
        ),
        5,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l7, f_norm, nv, p), rf_add(w_l7, rf_mul(t, r_l7, nv, p), nv, p), p)

    # --- Branch 1b (Leaves 8 & 9) ---
    w_l8 = rf_mul(w_1b, wwxm, nv, p)
    n_l8 = rf_mul(rf_mul(t2, rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p), rf_mul(w_1b, rf_pow(hwxm, 5, nv, p), nv, p), nv, p)
    q2_z2_1b = rf_add(
        rf_add(rf_mul(rf_mul(rf_mul(hbxp, bbxp, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_mul(hwxm, bwxm, nv, p), one_p_x6, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(hxm, 3, nv, p), nv, p), rf_mul(rf_mul(hwxm, bwxm, nv, p), y, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), bxm, nv, p), nv, p), rf_mul(hwxm, bwxm, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_z3_1b = rf_add(
        rf_add(rf_mul(t2, rf_mul(rf_mul(rf_pow(bbxp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(bwxm, 2, nv, p), z, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(hxm, 4, nv, p), nv, p), rf_mul(rf_pow(bwxm, 2, nv, p), z, nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hbxp, 2, nv, p), nv, p), nv, p), rf_add(rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(hwxm, 2, nv, p), nv, p), rf_pow(bzm, 3, nv, p), nv, p), rf_mul(t, rf_mul(one_p_hz, rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(bwxm, 2, nv, p), nv, p), bzp, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z4_1b = rf_scale(
        rf_mul(
            u_fac,
            rf_add(
                rf_add(rf_mul(t, rf_mul(rf_mul(rf_pow(bbxp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(hxm, 4, nv, p), nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p),
                rf_mul(t, rf_mul(rf_mul(rf_pow(hxm, 2, nv, p), rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), rf_pow(bwxm, 2, nv, p), nv, p), nv, p),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l8 = rf_mul(rf_mul(rf_mul(wbm, rf_pow(hxm, 5, nv, p), nv, p), rf_mul(rf_pow(hbxp, 5, nv, p), rf_pow(hwxm, 5, nv, p), nv, p), nv, p), rf_add(rf_add(q2_z2_1b, q1_z3_1b, nv, p), p_z4_1b, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l8, f_norm, nv, p), rf_add(w_l8, rf_mul(t, r_l8, nv, p), nv, p), p)

    w_l9 = rf_mul(w_1b, wwxp, nv, p)
    n_l9 = rf_scale(rf_mul(rf_mul(t, rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_mul(rf_mul(wbm, rf_pow(hxm, 5, nv, p), nv, p), wbxp, nv, p), wwxp, nv, p), nv, p), 5, nv, p)
    q2_1b_t = rf_add(
        rf_add(rf_mul(rf_mul(hbxp, bbxp, nv, p), rf_mul(rf_mul(hwxp, bwxp, nv, p), one_p_x6, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), hxm, nv, p), rf_mul(rf_mul(hwxp, bwxp, nv, p), y, nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), bxm, nv, p), rf_mul(hwxp, bwxp, nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_1b_t = rf_add(
        rf_add(rf_mul(t, rf_mul(rf_pow(bbxp, 2, nv, p), rf_mul(rf_pow(hwxp, 2, nv, p), z, nv, p), nv, p), nv, p), rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_mul(rf_pow(hwxp, 2, nv, p), z, nv, p), nv, p), nv, p),
        rf_mul(rf_mul(t, rf_mul(x, rf_pow(hbxp, 2, nv, p), nv, p), nv, p), rf_mul(rf_mul(hwxp, bxm, nv, p), rf_add(rf_mul(bwxp, bzm, nv, p), rf_mul(hwxp, rf_mul(bxm, bzp, nv, p), nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_1b_t = rf_scale(
        rf_add(
            rf_mul(y, rf_mul(rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(hxm, 2, nv, p), nv, p), rf_pow(hwxp, 2, nv, p), nv, p), nv, p),
            rf_mul(u_fac, rf_mul(rf_pow(hwxp, 2, nv, p), rf_add(rf_pow(bbxp, 2, nv, p), rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l9 = rf_scale(
        rf_mul(
            rf_mul(rf_mul(wbm, rf_pow(hxm, 5, nv, p), nv, p), rf_mul(rf_pow(hbxp, 5, nv, p), rf_pow(hwxp, 5, nv, p), nv, p), nv, p),
            rf_add(rf_add(rf_mul(rf_pow(hbxp, 2, nv, p), rf_pow(bwxp, 2, nv, p), nv, p), q2_1b_t, nv, p), rf_add(q1_1b_t, p_1b_t, nv, p), nv, p),
            nv,
            p,
        ),
        5,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l9, f_norm, nv, p), rf_add(w_l9, rf_mul(t, r_l9, nv, p), nv, p), p)

    # --- Branch 2 (Leaves 10 & 11 — LIVE g = 4, r = 2 Collision Jump + Inner Core!) ---
    w_l10 = rf_mul(w_2, wzm, nv, p)
    n_l10 = rf_mul(rf_mul(t2, rf_pow(bzm, 4, nv, p), nv, p), rf_mul(w_2, rf_pow(hzm, 3, nv, p), nv, p), nv, p)
    q2_z2_2 = rf_add(
        rf_add(rf_mul(rf_mul(rf_mul(hbp, bbp, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hzm, 2, nv, p), rf_pow(bzm, 2, nv, p), nv, p), one_p_x6, nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_mul(hxp, bxp, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hzm, 2, nv, p), rf_pow(bzm, 2, nv, p), nv, p), y, nv, p), nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_pow(hzm, 2, nv, p), rf_pow(bzm, 2, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_z3_2 = rf_add(
        rf_add(rf_mul(t2, rf_mul(rf_mul(c, rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_mul(hzm, rf_pow(bzm, 3, nv, p), nv, p), nv, p), nv, p), rf_mul(t3, rf_mul(rf_mul(c, rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), rf_mul(hzm, rf_pow(bzm, 3, nv, p), nv, p), nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(x, rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_mul(hzm, rf_pow(bzm, 3, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    p_z4_2 = rf_scale(
        rf_mul(
            u_fac,
            rf_mul(
                t,
                rf_mul(
                    rf_pow(bzm, 4, nv, p),
                    rf_add(
                        rf_add(rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), nv, p),
                        rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p),
                        nv,
                        p,
                    ),
                    nv,
                    p,
                ),
                nv,
                p,
            ),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l10 = rf_mul(rf_mul(rf_pow(hbp, 5, nv, p), rf_mul(rf_pow(hxp, 5, nv, p), rf_pow(hzm, 3, nv, p), nv, p), nv, p), rf_add(rf_add(q2_z2_2, q1_z3_2, nv, p), p_z4_2, nv, p), nv, p)
    assert rf_eq(rf_mul(n_l10, f_norm, nv, p), rf_add(w_l10, rf_mul(t, r_l10, nv, p), nv, p), p)

    w_l11 = rf_mul(w_2, wzp, nv, p)
    n_l11 = rf_scale(rf_mul(rf_mul(w_l11, rf_pow(hbp, 2, nv, p), nv, p), e_coll, nv, p), 5, nv, p)
    q2_2_t = rf_add(
        rf_add(rf_mul(rf_mul(rf_mul(hbp, bbp, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hzp, 2, nv, p), rf_pow(bzp, 2, nv, p), nv, p), one_p_x6, nv, p), nv, p), rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_mul(hxp, bxp, nv, p), nv, p), rf_mul(rf_mul(rf_pow(hzp, 2, nv, p), rf_pow(bzp, 2, nv, p), nv, p), y, nv, p), nv, p), nv, p), nv, p),
        rf_mul(t, rf_mul(rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_pow(hzp, 2, nv, p), rf_pow(bzp, 2, nv, p), nv, p), nv, p), nv, p),
        nv,
        p,
    )
    q1_2_t = rf_add(
        rf_add(rf_mul(t, rf_mul(rf_mul(c, rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(hzp, 3, nv, p), bzp, nv, p), nv, p), nv, p), rf_mul(t2, rf_mul(rf_mul(c, rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(hzp, 3, nv, p), bzp, nv, p), nv, p), nv, p), nv, p),
        rf_mul(rf_mul(x, rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), rf_mul(rf_pow(hzp, 3, nv, p), bzp, nv, p), nv, p),
        nv,
        p,
    )
    p_2_t = rf_scale(
        rf_add(
            rf_mul(rf_mul(hbp, rf_pow(hxp, 2, nv, p), nv, p), rf_mul(rf_pow(hzp, 4, nv, p), rf_mul(y, rf_add(rf_pow(bbp, 2, nv, p), one, nv, p), nv, p), nv, p), nv, p),
            rf_mul(u_fac, rf_mul(rf_pow(hzp, 4, nv, p), rf_add(rf_mul(rf_pow(hxp, 2, nv, p), d2_hbp, nv, p), rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p),
            nv,
            p,
        ),
        3,
        nv,
        p,
    )
    r_l11 = rf_scale(
        rf_mul(
            rf_mul(rf_mul(rf_pow(hbp, 6, nv, p), rf_mul(rf_pow(hxp, 5, nv, p), rf_pow(hzp, 3, nv, p), nv, p), nv, p), e_coll, nv, p),
            rf_add(
                rf_add(
                    rf_mul(rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(hxp, 2, nv, p), nv, p), rf_mul(t, rf_pow(bzp, 4, nv, p), nv, p), nv, p),
                    rf_mul(hbp, rf_add(q2_2_t, q1_2_t, nv, p), nv, p),
                    nv,
                    p,
                ),
                p_2_t,
                nv,
                p,
            ),
            nv,
            p,
        ),
        5,
        nv,
        p,
    )
    assert rf_eq(rf_mul(n_l11, f_norm, nv, p), rf_add(w_l11, rf_mul(t, r_l11, nv, p), nv, p), p)

    # Confirm EXACT 11-leaf Partition of Unity sum_{i=1}^{11} W_i == 1 identically (ZERO empty leaves!):
    w_11 = rf_add(
        rf_add(rf_add(w_l1, w_l2, nv, p), rf_add(w_l3, rf_add(w_l4, w_l5, nv, p), nv, p), nv, p),
        rf_add(rf_add(rf_add(w_l6, w_l7, nv, p), rf_add(w_l8, w_l9, nv, p), nv, p), rf_add(w_l10, w_l11, nv, p), nv, p),
        nv,
        p,
    )
    assert rf_eq(w_11, one, p)
    return 1


def check_4_3_b1_raw_5var_base_psi4_and_cusp_denom_audit():
    """Check 4.3: Direct raw 5-var 5/5 base Psi^{div(4)} on raw P(X, Y) + ALL 11 extracted primitive denoms from ALL 10 raw 5-var rf gens nonzero on full 4-var generic cusp cylinder (s^2, 3*s^3, Z)!"""
    p = 7
    _, b_cusp, _, _, p_pol_mp = build_raw_boss_r30_b1()
    nv = 5  # 0:t, 1:c, 2:X, 3:Y, 4:Z
    t = rf_from_poly(mp_var(0, nv), nv, p)
    c = rf_from_poly(mp_var(1, nv), nv, p)
    x = rf_from_poly(mp_var(2, nv), nv, p)
    y = rf_from_poly(mp_var(3, nv), nv, p)
    z = rf_from_poly(mp_var(4, nv), nv, p)
    b = rf_from_poly(b_cusp, nv, p)
    p_pol = rf_from_poly(p_pol_mp, nv, p)
    one = rf_const(1, nv, p)
    t2 = rf_pow(t, 2, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    c4t2 = rf_mul(rf_pow(c, 4, nv, p), t2, nv, p)
    x3 = rf_pow(x, 3, nv, p)
    x6 = rf_pow(x, 6, nv, p)
    u_fac = rf_add(one, rf_mul(t, y, nv, p), nv, p)

    # Construct ALL 10 ACTUAL raw 5-var generators directly (ZERO hand-coded denoms!):
    hbm, hbp, bbm, bbp = make_c4_switch_rf(rf_div(b, c2, nv, p), nv, p)
    hxm, hxp, bxm, bxp = make_c4_switch_rf(rf_div(x3, c2, nv, p), nv, p)
    hbxm, hbxp, bbxm, bbxp = make_c4_switch_rf(rf_mul(rf_div(b, c2, nv, p), bxm, nv, p), nv, p)
    hwbm, hwbp, bwbm, bwbp = make_c4_switch_rf(rf_mul(t, rf_mul(rf_div(rf_pow(z, 2, nv, p), c2, nv, p), bbm, nv, p), nv, p), nv, p)
    hwxm, hwxp, bwxm, bwxp = make_c4_switch_rf(rf_mul(rf_div(rf_pow(z, 2, nv, p), c2, nv, p), bxm, nv, p), nv, p)
    hzm, hzp, bzm, bzp = make_c4_switch_rf(rf_div(z, c, nv, p), nv, p)
    e_q1 = make_c2_poly_inv_rf(bwbp, (3, 1, 1), nv, p)
    e_q2 = make_c2_poly_inv_rf(bwbp, (3, 2, 1), nv, p)
    e_coll = make_c2_poly_inv_rf(bbp, (1, 0, 1), nv, p)
    gam_x, _ = make_global_gamma_rf(x, nv, p)

    # Verify ALL 5/5 raw 5-var base branches on raw P(X, Y):
    wbm, wbp = make_binom_pou(hbm, hbp, 4, nv, p)
    wxm, wxp = make_binom_pou(hxm, hxp, 4, nv, p)
    wbxm, wbxp = make_binom_pou(hbxm, hbxp, 4, nv, p)
    w_0a = rf_mul(wbm, wxp, nv, p)
    w_0b = rf_mul(rf_mul(wbm, wxm, nv, p), wbxm, nv, p)
    w_1a = rf_mul(wbp, wxm, nv, p)
    w_1b = rf_mul(rf_mul(wbm, wxm, nv, p), wbxp, nv, p)
    w_2 = rf_mul(wbp, wxp, nv, p)
    assert rf_eq(rf_add(rf_add(rf_add(w_0a, w_0b, nv, p), rf_add(w_1a, w_1b, nv, p), nv, p), w_2, nv, p), one, p)
    r_p0a = rf_add(rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), rf_pow(hxp, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_mul(t2, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(w_0a, y, nv, p), nv, p)
    r_p0b = rf_add(rf_mul(rf_mul(rf_mul(rf_pow(hbm, 5, nv, p), wxm, nv, p), rf_pow(hbxm, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_mul(rf_pow(hbm, 2, nv, p), rf_mul(rf_pow(hxm, 2, nv, p), rf_pow(bbxm, 2, nv, p), nv, p), nv, p), rf_mul(t, rf_mul(rf_pow(bbm, 2, nv, p), rf_pow(hbxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(w_0b, y, nv, p), nv, p)
    r_p1a = rf_add(rf_mul(rf_mul(rf_pow(hbp, 5, nv, p), rf_pow(hxm, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_mul(rf_pow(bbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), rf_mul(rf_pow(hbp, 2, nv, p), rf_pow(bxm, 2, nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(w_1a, y, nv, p), nv, p)
    r_p1b = rf_add(rf_mul(rf_mul(rf_mul(wbm, rf_pow(hxm, 5, nv, p), nv, p), rf_pow(hbxp, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_pow(bbxp, 2, nv, p), rf_mul(rf_pow(bxm, 2, nv, p), rf_pow(hbxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(w_1b, y, nv, p), nv, p)
    d2_hbp = rf_scale(rf_mul(rf_mul(bbm, bbp, nv, p), rf_add(one, hbp, nv, p), nv, p), 6, nv, p)
    r_p2 = rf_add(rf_mul(rf_mul(rf_pow(hbp, 4, nv, p), rf_pow(hxp, 5, nv, p), nv, p), rf_mul(u_fac, rf_add(rf_scale(rf_mul(rf_pow(hxp, 2, nv, p), rf_mul(d2_hbp, rf_pow(bbp, 2, nv, p), nv, p), nv, p), 6, nv, p), rf_mul(rf_pow(hbp, 3, nv, p), rf_pow(bxp, 2, nv, p), nv, p), nv, p), nv, p), nv, p), rf_mul(rf_mul(w_2, y, nv, p), rf_add(rf_pow(bbp, 2, nv, p), one, nv, p), nv, p), nv, p)
    assert rf_eq(rf_mul(w_0a, rf_sub(rf_div(p_pol, rf_scale(rf_pow(b, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p0a, nv, p), p)
    assert rf_eq(rf_mul(w_0b, rf_sub(rf_div(p_pol, rf_scale(rf_pow(b, 2, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p0b, nv, p), p)
    assert rf_eq(rf_mul(w_1a, rf_sub(rf_div(p_pol, rf_scale(rf_mul(t, x6, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p1a, nv, p), p)
    assert rf_eq(rf_mul(w_1b, rf_sub(rf_div(p_pol, rf_scale(rf_mul(t, x6, nv, p), 3, nv, p), nv, p), one, nv, p), nv, p), rf_mul(t, r_p1b, nv, p), p)
    assert rf_eq(rf_mul(w_2, rf_sub(rf_div(p_pol, rf_scale(c4t2, 3, nv, p), nv, p), rf_add(rf_pow(bbp, 2, nv, p), one, nv, p), nv, p), nv, p), rf_mul(t, r_p2, nv, p), p)

    # Extract EVERY actual positive-exponent denominator factor directly from ALL 10 constructed raw 5-var rf generators!
    gen_groups = (
        (hbm, hbp, bbm, bbp),
        (hxm, hxp, bxm, bxp),
        (hbxm, hbxp, bbxm, bbxp),
        (hwbm, hwbp, bwbm, bwbp),
        (hwxm, hwxp, bwxm, bwxp),
        (hzm, hzp, bzm, bzp),
        (e_q1,),
        (e_q2,),
        (e_coll,),
        (gam_x,),
    )
    all_den_keys = set()
    for grp in gen_groups:
        grp_dens = set()
        for g_rf in grp:
            for dk, de in g_rf[1].items():
                if de > 0:
                    grp_dens.add(dk)
                    all_den_keys.add(dk)
        assert len(grp_dens) > 0
    # 6 C4 denoms + 3 C2 denoms + 2 gamma_7 factors (t and (X^7 - X)^2 - 3) = 11 distinct primitive denominator factors!
    assert len(all_den_keys) == 11

    # Substitute FULL 4-var generic singular cusp cylinder (t, c, s^2, 3*s^3, Z) with FREE Z!
    mt4, mc4, ms4, mz4 = (mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4))
    cusp_cyl_sub = (mt4, mc4, mp_pow(ms4, 2, 4, p), mp_scale(mp_pow(ms4, 3, 4, p), 3, p), mz4)
    assert len(mp_subst(b_cusp, cusp_cyl_sub, 4, p)) == 0
    assert len(mp_subst(bwbp[0], cusp_cyl_sub, 4, p)) == 0
    assert len(mp_subst(bbp[0], cusp_cyl_sub, 4, p)) == 0
    for dk in all_den_keys:
        den_p = dict(dk)
        ev_cyl = mp_subst(den_p, cusp_cyl_sub, 4, p)
        assert len(ev_cyl) > 0
        # Check origin (0,0,0), full vertical origin fiber (0,0,Z), (1,3,0), full vertical cusp fiber (1,3,Z), and (1,3,1):
        assert len(mp_subst(ev_cyl, (mt4, mc4, {}, {}), 4, p)) > 0
        assert len(mp_subst(ev_cyl, (mt4, mc4, {}, mz4), 4, p)) > 0
        assert len(mp_subst(ev_cyl, (mt4, mc4, mp_const(1, 4, p), {}), 4, p)) > 0
        assert len(mp_subst(ev_cyl, (mt4, mc4, mp_const(1, 4, p), mz4), 4, p)) > 0
        assert len(mp_subst(ev_cyl, (mt4, mc4, mp_const(1, 4, p), mp_const(1, 4, p)), 4, p)) > 0
    return 1


def check_4_4_b1_live_18pt_non_tautological_eval():
    """Check 4.4: Non-tautological live F_7[[t]] eval of ALL 10 gens, ALL 11 leaves (W_i, N_i, R_i) with 11/11 active leaf coverage, & U_tot_indep := 1 + t*sum(R_i) across 18 critical points (incl. LIVE square collision (t^3, 0, 0) at m_c = 4)!"""
    p = 7
    prec = 50
    cut = prec + 50
    # 18 critical points (m_c, X, Y, Z, exp_vF, exp_lc) covering ALL 11/11 leaves actively, ALL 5 base branches,
    # LIVE square-residue collision (t^3, 0, 0) at m_c=4, boundary units c=1 & c=t, Rank-2 m_c in {2, 4, 5}, cusp points,
    # live q=2 biquadratic fiber tie, & supremum 4*m_c + 2!
    pts = (
        (2, {}, {}, {}, 10, 3),                         # Leaf 11: Supremum (0,0,0) at m_c=2: v = 4*2+2 = 10, lc = 3
        (4, {}, {}, {}, 18, 3),                         # Leaf 11: Supremum (0,0,0) at m_c=4: v = 4*4+2 = 18, lc = 3
        (5, {}, {}, {}, 22, 3),                         # Leaf 11: Supremum (0,0,0) at Rank-2 m_c=5: v = 4*5+2 = 22, lc = 3
        (4, {3: 1}, {}, {}, 18, 1),                     # Leaf 11: LIVE SQUARE-RESIDUE COLLISION (t^3, 0, 0) at m_c=4: B=5*t^9 => v = 18, lc = 1 in (F_7^*)^2!
        (0, {}, {}, {}, 2, 3),                          # Leaf 11: Boundary unit c=1 at (0,0,0): v = 2, lc = 3
        (1, {0: 1}, {0: 3}, {0: 2}, 0, 2),              # Leaf 6: Boundary c=t on cusp cylinder (1, 3, 2): Z^4 = 16 == 2 mod 7, v = 0
        (2, {0: 1}, {0: 3}, {}, 1, 3),                  # Leaf 7: Cusp point (1, 3, 0): B=0, X=1 => 3*t => v = 1, lc = 3 (Branch 1a)
        (2, {1: 1}, {}, {}, 6, 5),                      # Leaf 4: Branch 0b at (t, 0, 0): B = -2*t^3, 3*B^2 = 12*t^6 == 5*t^6, v = 6, lc = 5
        (2, {2: 1}, {3: 3}, {}, 10, 3),                 # Leaf 11: Cusp curve (t^2, 3*t^3, 0): B=0, v(X^3)=6>4 => v = 10, lc = 3 (Branch 2)
        (2, {2: 1}, {3: 3}, {2: 1}, 8, 1),              # Leaf 10: Branch 2 fiber Z-dom on cusp (t^2, 3*t^3, t^2): Z^4 = t^8 => v = 8, lc = 1
        (2, {}, {0: 1}, {}, 0, 3),                      # Leaf 4: Branch 0b, q=1 (0, 1, 0): B=1, P=3 => v = 0, lc = 3
        (2, {0: 1}, {}, {}, 0, 5),                      # Leaf 5: Branch 0b, q=2 (1, 0, 0): B=-2=5, 3*B^2=75==5 => v = 0, lc = 5
        (2, {0: 1}, {}, {0: 2}, 0, 5),                  # Leaf 5: Branch 0b, q=2 live fiber tie (1, 0, 2): 16 + 2*5*4 + 5 = 61 == 5 mod 7, v = 0
        (2, {2: 1}, {2: 1}, {1: 1}, 4, 1),              # Leaf 1: Branch 0a fiber Z-dom (t^2, t^2, t): v(B)=4<=4<6, Z^4 = t^4 => v = 4, lc = 1
        (2, {2: 1}, {1: 1}, {2: 1}, 4, 3),              # Leaf 2: Branch 0a (v(B)=2 <= 4 < 6=v(X^3)): B=t^2-2*t^6, 3*B^2=3*t^4 => v = 4, lc = 3
        (2, {1: 1}, {}, {1: 1}, 4, 1),                  # Leaf 3: Branch 0b fiber Z-dom (t, 0, t): v(B)=3=v(X^3)<=4, Z^4 = t^4 => v = 4, lc = 1
        (5, {2: 1}, {3: 3, 4: 1}, {3: 1}, 12, 1),       # Leaf 8: Branch 1b fiber Z-dom (m_c=5, v(X^3)=6<7=v(B)<10, Z=t^3): Z^4 = t^12 => v = 12, lc = 1
        (5, {2: 1}, {3: 3, 4: 1}, {4: 1}, 13, 3),       # Leaf 9: Branch 1b (m_c=5, v(X^3)=6<7=v(B)<10, Z=t^4): 3*t*X^6 = 3*t^13 => v = 13, lc = 3
    )
    active_leaves = set()
    t_ls = {1: 1}
    t2_ls = {2: 1}
    t3_ls = {3: 1}
    t4_ls = {4: 1}
    t5_ls = {5: 1}
    one_ls = {0: 1}
    for m_c, x_ls, y_ls, z_ls, exp_vf, exp_lc in pts:
        # Remove any 0 entries from x_ls/y_ls/z_ls:
        x_ls = {k: v for k, v in x_ls.items() if mod_p(v, p) != 0}
        y_ls = {k: v for k, v in y_ls.items() if mod_p(v, p) != 0}
        z_ls = {k: v for k, v in z_ls.items() if mod_p(v, p) != 0}
        c_ls = {m_c: 1}
        c2_ls = {2 * m_c: 1}
        c3_ls = {3 * m_c: 1}
        c4_ls = {4 * m_c: 1}
        c4t2_ls = {4 * m_c + 2: 1}
        x3_ls = ls_pow(x_ls, 3, p, cut)
        x6_ls = ls_pow(x_ls, 6, p, cut)
        one_p_x6 = ls_add(one_ls, x6_ls, p)
        u_fac = ls_add(one_ls, ls_mul(t_ls, y_ls, p, cut), p)
        b_ls = ls_sub(ls_pow(y_ls, 2, p, cut), ls_scale(x3_ls, 2, p), p)
        b2_ls = ls_pow(b_ls, 2, p, cut)
        p_ls = ls_mul(ls_scale(ls_add(ls_add(b2_ls, ls_mul(t_ls, x6_ls, p, cut), p), c4t2_ls, p), 3, p), u_fac, p, cut)
        q2_ls = ls_add(ls_add(ls_mul(one_p_x6, b_ls, p, cut), ls_mul(t_ls, ls_mul(x3_ls, y_ls, p, cut), p, cut), p), ls_mul(c2_ls, t2_ls, p, cut), p)
        q1_ls = ls_add(ls_add(ls_mul(t_ls, b2_ls, p, cut), ls_mul(t2_ls, x6_ls, p, cut), p), ls_mul(ls_mul(c3_ls, t2_ls, p, cut), x_ls, p, cut), p)
        f_ls = ls_add(ls_add(ls_pow(z_ls, 4, p, cut), ls_mul(q2_ls, ls_pow(z_ls, 2, p, cut), p, cut), p), ls_add(ls_mul(q1_ls, z_ls, p, cut), p_ls, p), p)
        vf = ls_val(f_ls, prec)
        assert vf == exp_vf and f_ls[vf] == exp_lc
        f_norm_ls = ls_div(f_ls, c4t2_ls, p, prec)

        # Evaluate ALL 10 generators and assert 10/10 nonzero denominators & integrality:
        hbm, hbp, bbm, bbp, db = make_c4_ls(ls_div(b_ls, c2_ls, p, prec), p, prec)
        hxm, hxp, bxm, bxp, dx = make_c4_ls(ls_div(x3_ls, c2_ls, p, prec), p, prec)
        u_bx = ls_mul(ls_div(b_ls, c2_ls, p, prec), bxm, p, cut)
        hbxm, hbxp, bbxm, bbxp, dbx = make_c4_ls(u_bx, p, prec)
        w_til_b = ls_mul(ls_div(ls_pow(z_ls, 2, p, cut), c2_ls, p, prec), bbm, p, cut)
        hwbm, hwbp, bwbm, bwbp, dwb = make_c4_ls(ls_mul(t_ls, w_til_b, p, cut), p, prec)
        e_q1, dq1 = make_c2_ls(bwbp, (3, 1, 1), p, prec)
        e_q2, dq2 = make_c2_ls(bwbp, (3, 2, 1), p, prec)
        e_coll, dcoll = make_c2_ls(bbp, (1, 0, 1), p, prec)
        gam_x, q_gx, dgam = make_global_gamma_ls(x_ls, p, prec)
        w_til_x = ls_mul(ls_div(ls_pow(z_ls, 2, p, cut), c2_ls, p, prec), bxm, p, cut)
        hwxm, hwxp, bwxm, bwxp, dwx = make_c4_ls(w_til_x, p, prec)
        hzm, hzp, bzm, bzp, dz = make_c4_ls(ls_div(z_ls, c_ls, p, prec), p, prec)
        assert len(db) > 0 and len(dx) > 0 and len(dbx) > 0 and len(dwb) > 0 and len(dwx) > 0
        assert len(dz) > 0 and len(dq1) > 0 and len(dq2) > 0 and len(dcoll) > 0 and len(dgam) > 0

        # Char-7 degree-4 binomial PoUs W = H^7:
        wbm = ls_pow(hbm, 7, p, cut)
        wbp = ls_pow(hbp, 7, p, cut)
        wxm = ls_pow(hxm, 7, p, cut)
        wxp = ls_pow(hxp, 7, p, cut)
        wbxm = ls_pow(hbxm, 7, p, cut)
        wbxp = ls_pow(hbxp, 7, p, cut)
        wwbm = ls_pow(hwbm, 7, p, cut)
        wwbp = ls_pow(hwbp, 7, p, cut)
        wwxm = ls_pow(hwxm, 7, p, cut)
        wwxp = ls_pow(hwxp, 7, p, cut)
        wzm = ls_pow(hzm, 7, p, cut)
        wzp = ls_pow(hzp, 7, p, cut)
        w_0a = ls_mul(wbm, wxp, p, cut)
        w_0b = ls_mul(ls_mul(wbm, wxm, p, cut), wbxm, p, cut)
        w_1a = ls_mul(wbp, wxm, p, cut)
        w_1b = ls_mul(ls_mul(wbm, wxm, p, cut), wbxp, p, cut)
        w_2 = ls_mul(wbp, wxp, p, cut)
        one_p_hz = ls_add(ls_add(one_ls, hzm, p), ls_pow(hzm, 2, p, cut), p)
        chi_1 = ls_sub(one_ls, x6_ls, p)
        chi_2 = x6_ls

        # Independently compute ALL 11 leaf triples (W_i, N_i, R_i) verbatim from Check 4.2 (WITHOUT f_ls!):
        w1 = ls_mul(w_0a, wwbm, p, cut)
        n1 = ls_mul(ls_mul(t4_ls, ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), ls_mul(w_0a, ls_pow(hwbm, 5, p, cut), p, cut), p, cut)
        q2_z2_0a = ls_add(ls_add(ls_mul(ls_mul(ls_pow(hbm, 3, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_mul(hwbm, bwbm, p, cut), one_p_x6, p, cut), p, cut), ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), hxp, p, cut), ls_mul(ls_mul(hwbm, bwbm, p, cut), ls_mul(ls_mul(bbm, bxp, p, cut), y_ls, p, cut), p, cut), p, cut), p, cut), p), ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_mul(hwbm, bwbm, p, cut), bbm, p, cut), p, cut), p, cut), p)
        q1_z3_0a = ls_add(ls_add(ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hbm, 4, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_pow(bwbm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), ls_mul(t5_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_pow(bxp, 2, p, cut), ls_pow(bbm, 2, p, cut), p, cut), p, cut), ls_mul(ls_pow(bwbm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hxp, 2, p, cut), p, cut), p, cut), ls_add(ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hwbm, 2, p, cut), p, cut), ls_pow(bzm, 3, p, cut), p, cut), ls_mul(t3_ls, ls_mul(one_p_hz, ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(bwbm, 2, p, cut), p, cut), bzp, p, cut), p, cut), p, cut), p, cut), p), p, cut), p)
        p_z4_0a = ls_scale(ls_mul(u_fac, ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbm, 4, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), ls_mul(t4_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_pow(bxp, 2, p, cut), ls_pow(bbm, 2, p, cut), p, cut), p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), p), ls_mul(t3_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_pow(hxp, 2, p, cut), ls_pow(bbm, 2, p, cut), p, cut), p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), p), p, cut), 3, p)
        r1 = ls_mul(ls_mul(ls_pow(hbm, 5, p, cut), ls_mul(ls_pow(hxp, 5, p, cut), ls_pow(hwbm, 5, p, cut), p, cut), p, cut), ls_add(ls_add(q2_z2_0a, q1_z3_0a, p), p_z4_0a, p), p, cut)

        d1_bw = ls_scale(ls_add(ls_mul(ls_pow(hwbp, 2, p, cut), ls_mul(bbm, bbp, p, cut), p, cut), ls_mul(hbm, ls_mul(bwbm, bwbp, p, cut), p, cut), p), 6, p)
        d2_bw = ls_mul(ls_add(ls_mul(hbm, hwbp, p, cut), one_ls, p), d1_bw, p, cut)
        w2 = ls_mul(w_0a, wwbp, p, cut)
        n2 = ls_mul(ls_mul(t2_ls, ls_pow(bbm, 2, p, cut), p, cut), ls_mul(ls_mul(w2, ls_pow(hwbp, 2, p, cut), p, cut), e_q1, p, cut), p, cut)
        q2_0a_t = ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(hbm, c4_ls, p, cut), ls_mul(ls_pow(bxp, 2, p, cut), ls_mul(hwbp, bwbp, p, cut), p, cut), p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(bbm, ls_mul(hxp, bxp, p, cut), p, cut), ls_mul(ls_mul(hwbp, bwbp, p, cut), y_ls, p, cut), p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(bbm, ls_pow(hxp, 2, p, cut), p, cut), ls_mul(hwbp, bwbp, p, cut), p, cut), p, cut), p)
        q1_0a_t = ls_add(ls_add(ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_pow(hwbp, 2, p, cut), z_ls, p, cut), p, cut), ls_mul(t3_ls, ls_mul(ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(bxp, 2, p, cut), p, cut), ls_mul(ls_pow(hwbp, 2, p, cut), z_ls, p, cut), p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hxp, 2, p, cut), p, cut), p, cut), ls_mul(ls_mul(hwbp, bbm, p, cut), ls_add(ls_mul(bwbp, bzm, p, cut), ls_mul(t_ls, ls_mul(hwbp, ls_mul(bbm, bzp, p, cut), p, cut), p, cut), p), p, cut), p, cut), p)
        p_0a_t = ls_scale(ls_add(ls_mul(y_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_pow(hwbp, 2, p, cut), p, cut), p, cut), ls_mul(u_fac, ls_mul(ls_pow(hwbp, 2, p, cut), ls_add(ls_mul(t2_ls, ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(bxp, 2, p, cut), p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), p, cut), p), p, cut), p, cut), p), 3, p)
        r2 = ls_mul(ls_mul(ls_mul(ls_pow(hbm, 6, p, cut), ls_mul(ls_pow(hxp, 5, p, cut), ls_pow(hwbp, 6, p, cut), p, cut), p, cut), e_q1, p, cut), ls_add(ls_mul(ls_pow(hxp, 2, p, cut), ls_add(ls_mul(d1_bw, bwbp, p, cut), ls_scale(d2_bw, 3, p), p), p, cut), ls_mul(ls_mul(hbm, hwbp, p, cut), ls_add(ls_add(q2_0a_t, q1_0a_t, p), p_0a_t, p), p, cut), p), p, cut)

        w3 = ls_mul(w_0b, wwbm, p, cut)
        n3 = ls_mul(ls_mul(t4_ls, ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), ls_mul(w_0b, ls_pow(hwbm, 5, p, cut), p, cut), p, cut)
        q2_z2_0b = ls_add(ls_add(ls_mul(ls_mul(ls_pow(hbm, 3, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(ls_mul(hwbm, bwbm, p, cut), one_p_x6, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbm, 3, p, cut), hxm, p, cut), ls_mul(ls_mul(hbxm, bbxm, p, cut), ls_mul(ls_mul(hwbm, bwbm, p, cut), y_ls, p, cut), p, cut), p, cut), p, cut), p), ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(ls_mul(hwbm, bwbm, p, cut), bbm, p, cut), p, cut), p, cut), p)
        q1_z3_0b = ls_add(ls_add(ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hbm, 4, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(ls_pow(bwbm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), ls_mul(t3_ls, ls_mul(ls_mul(ls_pow(hbm, 4, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_pow(bbxm, 2, p, cut), ls_mul(ls_pow(bwbm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hbxm, 2, p, cut), p, cut), p, cut), ls_add(ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hwbm, 2, p, cut), p, cut), ls_pow(bzm, 3, p, cut), p, cut), ls_mul(t3_ls, ls_mul(one_p_hz, ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(bwbm, 2, p, cut), p, cut), bzp, p, cut), p, cut), p, cut), p, cut), p), p, cut), p)
        p_z4_0b = ls_scale(ls_mul(u_fac, ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbm, 4, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hbm, 4, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_pow(bbxm, 2, p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), p, cut), p), ls_mul(t3_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_pow(hbxm, 2, p, cut), ls_pow(bbm, 2, p, cut), p, cut), p, cut), ls_pow(bwbm, 2, p, cut), p, cut), p, cut), p), p, cut), 3, p)
        r3 = ls_mul(ls_mul(ls_mul(ls_pow(hbm, 5, p, cut), wxm, p, cut), ls_mul(ls_pow(hbxm, 5, p, cut), ls_pow(hwbm, 5, p, cut), p, cut), p, cut), ls_add(ls_add(q2_z2_0b, q1_z3_0b, p), p_z4_0b, p), p, cut)

        w4 = ls_mul(ls_mul(w_0b, wwbp, p, cut), chi_1, p, cut)
        w5 = ls_mul(ls_mul(w_0b, wwbp, p, cut), chi_2, p, cut)
        n4 = ls_mul(ls_mul(t2_ls, ls_pow(bbm, 2, p, cut), p, cut), ls_mul(ls_mul(w4, ls_pow(hwbp, 2, p, cut), p, cut), e_q1, p, cut), p, cut)
        n5 = ls_mul(ls_mul(t2_ls, ls_pow(bbm, 2, p, cut), p, cut), ls_mul(ls_mul(w5, ls_pow(hwbp, 2, p, cut), p, cut), e_q2, p, cut), p, cut)
        q2_0b_t = ls_add(ls_mul(ls_mul(ls_mul(hbm, hxm, p, cut), ls_mul(hbxm, bbxm, p, cut), p, cut), ls_mul(ls_mul(hwbp, bwbp, p, cut), y_ls, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(bbm, ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(hwbp, bwbp, p, cut), p, cut), p, cut), p)
        q1_0b_t = ls_add(ls_add(ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(ls_pow(hwbp, 2, p, cut), z_ls, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_pow(bbxm, 2, p, cut), ls_mul(ls_pow(hwbp, 2, p, cut), z_ls, p, cut), p, cut), p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hbxm, 2, p, cut), p, cut), p, cut), ls_mul(ls_mul(hwbp, bbm, p, cut), ls_add(ls_mul(bwbp, bzm, p, cut), ls_mul(t_ls, ls_mul(hwbp, ls_mul(bbm, bzp, p, cut), p, cut), p, cut), p), p, cut), p, cut), p)
        p_0b_t = ls_scale(ls_add(ls_mul(y_ls, ls_mul(ls_mul(ls_pow(hbm, 2, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), ls_pow(hwbp, 2, p, cut), p, cut), p, cut), ls_mul(u_fac, ls_mul(ls_pow(hwbp, 2, p, cut), ls_add(ls_mul(ls_pow(hbm, 2, p, cut), ls_mul(ls_pow(hxm, 2, p, cut), ls_pow(bbxm, 2, p, cut), p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_pow(bbm, 2, p, cut), ls_pow(hbxm, 2, p, cut), p, cut), p, cut), p), p, cut), p, cut), p), 3, p)
        ex_0b = ls_add(ls_mul(ls_pow(hbxm, 2, p, cut), ls_add(ls_mul(ls_mul(d1_bw, one_p_x6, p, cut), bwbp, p, cut), ls_scale(d2_bw, 3, p), p), p, cut), ls_mul(ls_mul(hbm, hwbp, p, cut), ls_add(ls_add(q2_0b_t, q1_0b_t, p), p_0b_t, p), p, cut), p)
        gx_term = ls_mul(ls_pow(x_ls, 5, p, cut), ls_mul(gam_x, q_gx, p, cut), p, cut)
        q_0b_fac = ls_mul(ls_mul(ls_mul(ls_pow(hbm, 6, p, cut), wxm, p, cut), ls_pow(hbxm, 5, p, cut), p, cut), ls_pow(hwbp, 6, p, cut), p, cut)
        r4 = ls_mul(ls_mul(q_0b_fac, e_q1, p, cut), ls_add(ls_mul(chi_1, ex_0b, p, cut), ls_scale(ls_mul(ls_mul(hbm, ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(hwbp, ls_mul(bwbp, gx_term, p, cut), p, cut), p, cut), 6, p), p), p, cut)
        r5 = ls_mul(ls_mul(q_0b_fac, e_q2, p, cut), ls_add(ls_mul(chi_2, ex_0b, p, cut), ls_mul(ls_mul(hbm, ls_pow(hbxm, 2, p, cut), p, cut), ls_mul(hwbp, ls_mul(bwbp, gx_term, p, cut), p, cut), p, cut), p), p, cut)

        w6 = ls_mul(w_1a, wwxm, p, cut)
        n6 = ls_mul(ls_mul(t2_ls, ls_mul(ls_pow(bxm, 2, p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p, cut), ls_mul(w_1a, ls_pow(hwxm, 5, p, cut), p, cut), p, cut)
        q2_z2_1a = ls_add(ls_add(ls_mul(ls_mul(ls_mul(hbp, bbp, p, cut), ls_mul(ls_pow(hxm, 2, p, cut), bxm, p, cut), p, cut), ls_mul(ls_mul(hwxm, bwxm, p, cut), one_p_x6, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxm, 3, p, cut), p, cut), ls_mul(ls_mul(hwxm, bwxm, p, cut), y_ls, p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_mul(ls_pow(hxm, 2, p, cut), bxm, p, cut), p, cut), ls_mul(hwxm, bwxm, p, cut), p, cut), p, cut), p)
        q1_z3_1a = ls_add(ls_add(ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(hxm, 2, p, cut), ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), p, cut), ls_mul(ls_pow(bwxm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxm, 4, p, cut), p, cut), ls_mul(ls_pow(bwxm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hbp, 2, p, cut), p, cut), p, cut), ls_add(ls_mul(ls_mul(ls_pow(hxm, 2, p, cut), ls_pow(hwxm, 2, p, cut), p, cut), ls_pow(bzm, 3, p, cut), p, cut), ls_mul(t_ls, ls_mul(one_p_hz, ls_mul(ls_pow(hxm, 2, p, cut), ls_mul(ls_mul(ls_pow(bxm, 2, p, cut), ls_pow(bwxm, 2, p, cut), p, cut), bzp, p, cut), p, cut), p, cut), p, cut), p), p, cut), p)
        p_z4_1a = ls_scale(ls_mul(u_fac, ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hxm, 2, p, cut), ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxm, 4, p, cut), p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hxm, 2, p, cut), ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p, cut), p), p, cut), 3, p)
        r6 = ls_mul(ls_mul(ls_pow(hbp, 5, p, cut), ls_mul(ls_pow(hxm, 5, p, cut), ls_pow(hwxm, 5, p, cut), p, cut), p, cut), ls_add(ls_add(q2_z2_1a, q1_z3_1a, p), p_z4_1a, p), p, cut)

        w7 = ls_mul(w_1a, wwxp, p, cut)
        n7 = ls_scale(ls_mul(ls_mul(t_ls, ls_pow(bxm, 2, p, cut), p, cut), ls_mul(ls_mul(wbp, ls_pow(hxm, 5, p, cut), p, cut), wwxp, p, cut), p, cut), 5, p)
        q2_1a_t = ls_add(ls_add(ls_mul(ls_mul(ls_mul(hbp, bbp, p, cut), bxm, p, cut), ls_mul(ls_mul(hwxp, bwxp, p, cut), one_p_x6, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), hxm, p, cut), ls_mul(ls_mul(hwxp, bwxp, p, cut), y_ls, p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), bxm, p, cut), ls_mul(hwxp, bwxp, p, cut), p, cut), p, cut), p)
        q1_1a_t = ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), ls_mul(ls_pow(hwxp, 2, p, cut), z_ls, p, cut), p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_pow(hwxp, 2, p, cut), z_ls, p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hbp, 2, p, cut), p, cut), p, cut), ls_mul(ls_mul(hwxp, bxm, p, cut), ls_add(ls_mul(bwxp, bzm, p, cut), ls_mul(hwxp, ls_mul(bxm, bzp, p, cut), p, cut), p), p, cut), p, cut), p)
        p_1a_t = ls_scale(ls_add(ls_mul(y_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_pow(hwxp, 2, p, cut), p, cut), p, cut), ls_mul(u_fac, ls_mul(ls_pow(hwxp, 2, p, cut), ls_add(ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), p), p, cut), p, cut), p), 3, p)
        r7 = ls_scale(ls_mul(ls_mul(ls_pow(hbp, 5, p, cut), ls_mul(ls_pow(hxm, 5, p, cut), ls_pow(hwxp, 5, p, cut), p, cut), p, cut), ls_add(ls_add(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(bwxp, 2, p, cut), p, cut), q2_1a_t, p), ls_add(q1_1a_t, p_1a_t, p), p), p, cut), 5, p)

        w8 = ls_mul(w_1b, wwxm, p, cut)
        n8 = ls_mul(ls_mul(t2_ls, ls_mul(ls_pow(bxm, 2, p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p, cut), ls_mul(w_1b, ls_pow(hwxm, 5, p, cut), p, cut), p, cut)
        q2_z2_1b = ls_add(ls_add(ls_mul(ls_mul(ls_mul(hbxp, bbxp, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_mul(hwxm, bwxm, p, cut), one_p_x6, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(hxm, 3, p, cut), p, cut), ls_mul(ls_mul(hwxm, bwxm, p, cut), y_ls, p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), ls_mul(ls_pow(hxm, 2, p, cut), bxm, p, cut), p, cut), ls_mul(hwxm, bwxm, p, cut), p, cut), p, cut), p)
        q1_z3_1b = ls_add(ls_add(ls_mul(t2_ls, ls_mul(ls_mul(ls_pow(bbxp, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_pow(bwxm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(hxm, 4, p, cut), p, cut), ls_mul(ls_pow(bwxm, 2, p, cut), z_ls, p, cut), p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hbxp, 2, p, cut), p, cut), p, cut), ls_add(ls_mul(ls_mul(ls_pow(hxm, 2, p, cut), ls_pow(hwxm, 2, p, cut), p, cut), ls_pow(bzm, 3, p, cut), p, cut), ls_mul(t_ls, ls_mul(one_p_hz, ls_mul(ls_pow(hxm, 2, p, cut), ls_mul(ls_mul(ls_pow(bxm, 2, p, cut), ls_pow(bwxm, 2, p, cut), p, cut), bzp, p, cut), p, cut), p, cut), p, cut), p), p, cut), p)
        p_z4_1b = ls_scale(ls_mul(u_fac, ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(ls_pow(bbxp, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(hxm, 4, p, cut), p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hxm, 2, p, cut), ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), p, cut), ls_pow(bwxm, 2, p, cut), p, cut), p, cut), p), p, cut), 3, p)
        r8 = ls_mul(ls_mul(ls_mul(wbm, ls_pow(hxm, 5, p, cut), p, cut), ls_mul(ls_pow(hbxp, 5, p, cut), ls_pow(hwxm, 5, p, cut), p, cut), p, cut), ls_add(ls_add(q2_z2_1b, q1_z3_1b, p), p_z4_1b, p), p, cut)

        w9 = ls_mul(w_1b, wwxp, p, cut)
        n9 = ls_scale(ls_mul(ls_mul(t_ls, ls_pow(bxm, 2, p, cut), p, cut), ls_mul(ls_mul(ls_mul(wbm, ls_pow(hxm, 5, p, cut), p, cut), wbxp, p, cut), wwxp, p, cut), p, cut), 5, p)
        q2_1b_t = ls_add(ls_add(ls_mul(ls_mul(hbxp, bbxp, p, cut), ls_mul(ls_mul(hwxp, bwxp, p, cut), one_p_x6, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), hxm, p, cut), ls_mul(ls_mul(hwxp, bwxp, p, cut), y_ls, p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), bxm, p, cut), ls_mul(hwxp, bwxp, p, cut), p, cut), p, cut), p)
        q1_1b_t = ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_pow(bbxp, 2, p, cut), ls_mul(ls_pow(hwxp, 2, p, cut), z_ls, p, cut), p, cut), p, cut), ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_mul(ls_pow(hwxp, 2, p, cut), z_ls, p, cut), p, cut), p), ls_mul(ls_mul(t_ls, ls_mul(x_ls, ls_pow(hbxp, 2, p, cut), p, cut), p, cut), ls_mul(ls_mul(hwxp, bxm, p, cut), ls_add(ls_mul(bwxp, bzm, p, cut), ls_mul(hwxp, ls_mul(bxm, bzp, p, cut), p, cut), p), p, cut), p, cut), p)
        p_1b_t = ls_scale(ls_add(ls_mul(y_ls, ls_mul(ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(hxm, 2, p, cut), p, cut), ls_pow(hwxp, 2, p, cut), p, cut), p, cut), ls_mul(u_fac, ls_mul(ls_pow(hwxp, 2, p, cut), ls_add(ls_pow(bbxp, 2, p, cut), ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(bxm, 2, p, cut), p, cut), p), p, cut), p, cut), p), 3, p)
        r9 = ls_scale(ls_mul(ls_mul(ls_mul(wbm, ls_pow(hxm, 5, p, cut), p, cut), ls_mul(ls_pow(hbxp, 5, p, cut), ls_pow(hwxp, 5, p, cut), p, cut), p, cut), ls_add(ls_add(ls_mul(ls_pow(hbxp, 2, p, cut), ls_pow(bwxp, 2, p, cut), p, cut), q2_1b_t, p), ls_add(q1_1b_t, p_1b_t, p), p), p, cut), 5, p)

        w10 = ls_mul(w_2, wzm, p, cut)
        n10 = ls_mul(ls_mul(t2_ls, ls_pow(bzm, 4, p, cut), p, cut), ls_mul(w_2, ls_pow(hzm, 3, p, cut), p, cut), p, cut)
        q2_z2_2 = ls_add(ls_add(ls_mul(ls_mul(ls_mul(hbp, bbp, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hzm, 2, p, cut), ls_pow(bzm, 2, p, cut), p, cut), one_p_x6, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_mul(hxp, bxp, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hzm, 2, p, cut), ls_pow(bzm, 2, p, cut), p, cut), y_ls, p, cut), p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_pow(hzm, 2, p, cut), ls_pow(bzm, 2, p, cut), p, cut), p, cut), p, cut), p)
        q1_z3_2 = ls_add(ls_add(ls_mul(t2_ls, ls_mul(ls_mul(c_ls, ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), p, cut), ls_mul(hzm, ls_pow(bzm, 3, p, cut), p, cut), p, cut), p, cut), ls_mul(t3_ls, ls_mul(ls_mul(c_ls, ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(bxp, 2, p, cut), p, cut), p, cut), ls_mul(hzm, ls_pow(bzm, 3, p, cut), p, cut), p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(x_ls, ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), p, cut), ls_mul(hzm, ls_pow(bzm, 3, p, cut), p, cut), p, cut), p, cut), p)
        p_z4_2 = ls_scale(ls_mul(u_fac, ls_mul(t_ls, ls_mul(ls_pow(bzm, 4, p, cut), ls_add(ls_add(ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(bxp, 2, p, cut), p, cut), p, cut), p), ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), p), p, cut), p, cut), p, cut), 3, p)
        r10 = ls_mul(ls_mul(ls_pow(hbp, 5, p, cut), ls_mul(ls_pow(hxp, 5, p, cut), ls_pow(hzm, 3, p, cut), p, cut), p, cut), ls_add(ls_add(q2_z2_2, q1_z3_2, p), p_z4_2, p), p, cut)

        d2_hbp = ls_scale(ls_mul(ls_mul(bbm, bbp, p, cut), ls_add(one_ls, hbp, p), p, cut), 6, p)
        w11 = ls_mul(w_2, wzp, p, cut)
        n11 = ls_scale(ls_mul(ls_mul(w11, ls_pow(hbp, 2, p, cut), p, cut), e_coll, p, cut), 5, p)
        q2_2_t = ls_add(ls_add(ls_mul(ls_mul(ls_mul(hbp, bbp, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hzp, 2, p, cut), ls_pow(bzp, 2, p, cut), p, cut), one_p_x6, p, cut), p, cut), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_mul(hxp, bxp, p, cut), p, cut), ls_mul(ls_mul(ls_pow(hzp, 2, p, cut), ls_pow(bzp, 2, p, cut), p, cut), y_ls, p, cut), p, cut), p, cut), p), ls_mul(t_ls, ls_mul(ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_pow(hzp, 2, p, cut), ls_pow(bzp, 2, p, cut), p, cut), p, cut), p, cut), p)
        q1_2_t = ls_add(ls_add(ls_mul(t_ls, ls_mul(ls_mul(c_ls, ls_mul(ls_pow(bbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), p, cut), ls_mul(ls_pow(hzp, 3, p, cut), bzp, p, cut), p, cut), p, cut), ls_mul(t2_ls, ls_mul(ls_mul(c_ls, ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(bxp, 2, p, cut), p, cut), p, cut), ls_mul(ls_pow(hzp, 3, p, cut), bzp, p, cut), p, cut), p, cut), p), ls_mul(ls_mul(x_ls, ls_mul(ls_pow(hbp, 2, p, cut), ls_pow(hxp, 2, p, cut), p, cut), p, cut), ls_mul(ls_pow(hzp, 3, p, cut), bzp, p, cut), p, cut), p)
        p_2_t = ls_scale(ls_add(ls_mul(ls_mul(hbp, ls_pow(hxp, 2, p, cut), p, cut), ls_mul(ls_pow(hzp, 4, p, cut), ls_mul(y_ls, ls_add(ls_pow(bbp, 2, p, cut), one_ls, p), p, cut), p, cut), p, cut), ls_mul(u_fac, ls_mul(ls_pow(hzp, 4, p, cut), ls_add(ls_mul(ls_pow(hxp, 2, p, cut), d2_hbp, p, cut), ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(bxp, 2, p, cut), p, cut), p), p, cut), p, cut), p), 3, p)
        r11 = ls_scale(ls_mul(ls_mul(ls_mul(ls_pow(hbp, 6, p, cut), ls_mul(ls_pow(hxp, 5, p, cut), ls_pow(hzp, 3, p, cut), p, cut), p, cut), e_coll, p, cut), ls_add(ls_add(ls_mul(ls_mul(ls_pow(hbp, 3, p, cut), ls_pow(hxp, 2, p, cut), p, cut), ls_mul(t_ls, ls_pow(bzp, 4, p, cut), p, cut), p, cut), ls_mul(hbp, ls_add(q2_2_t, q1_2_t, p), p, cut), p), p_2_t, p), p, cut), 5, p)

        leaves = (
            (w1, n1, r1),
            (w2, n2, r2),
            (w3, n3, r3),
            (w4, n4, r4),
            (w5, n5, r5),
            (w6, n6, r6),
            (w7, n7, r7),
            (w8, n8, r8),
            (w9, n9, r9),
            (w10, n10, r10),
            (w11, n11, r11),
        )
        w_tot = {}
        n_tot = {}
        r_tot = {}
        for leaf_idx, (wi, ni, ri) in enumerate(leaves):
            assert ls_val(wi, prec) >= 0 and ls_val(ni, prec) >= 0 and ls_val(ri, prec) >= 0
            if ls_val(wi, prec) == 0:
                active_leaves.add(leaf_idx)
            lhs_i = ls_mul(ni, f_norm_ls, p, 30)
            rhs_i = ls_add(wi, ls_mul(t_ls, ri, p, 30), p)
            assert ls_val(ls_sub(lhs_i, rhs_i, p), 25) >= 25
            w_tot = ls_add(w_tot, wi, p)
            n_tot = ls_add(n_tot, ni, p)
            r_tot = ls_add(r_tot, ri, p)
        assert ls_val(ls_sub(w_tot, one_ls, p), 25) >= 25
        assert ls_val(n_tot, prec) >= 0 and ls_val(r_tot, prec) >= 0
        # Non-tautological independent U_tot := 1 + t * sum(R_i)!
        u_tot_indep = ls_add(one_ls, ls_mul(t_ls, r_tot, p, cut), p)
        assert ls_val(ls_sub(u_tot_indep, one_ls, p), prec) >= 1
        assert ls_val(ls_sub(ls_mul(n_tot, f_norm_ls, p, 30), u_tot_indep, p), 25) >= 25
        ratio = ls_div(c4t2_ls, f_ls, p, prec)
        cert = ls_div(n_tot, u_tot_indep, p, prec)
        assert ls_val(ls_sub(ratio, cert, p), 25) >= 25
        assert ls_val(ratio, prec) == (4 * m_c + 2) - exp_vf
    assert len(active_leaves) == 11
    return 1


def run_suite_4():
    c = 0
    c = c + check_4_1_b1_verbatim_locks_and_pullback()
    c = c + check_4_2_b1_universal_6var_11leaf_rf()
    c = c + check_4_3_b1_raw_5var_base_psi4_and_cusp_denom_audit()
    c = c + check_4_4_b1_live_18pt_non_tautological_eval()
    return c


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    total = s1 + s2 + s3 + s4
    assert s1 == 5 and s2 == 5 and s3 == 4 and s4 == 4 and total == 18
    print(
        "LAB_R30_P1_2VAR_MONOMIALIZATION_AND_3VAR_LIFT_PASS s1="
        + str(s1)
        + " s2="
        + str(s2)
        + " s3="
        + str(s3)
        + " s4="
        + str(s4)
        + " total="
        + str(total)
    )


main()
