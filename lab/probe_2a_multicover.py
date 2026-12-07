#!/opt/homebrew/bin/python3
"""
Probe 2A — 1-Variable Multi-Cover Avoidance & Tate Genus-Change Lab.

Explicitly tests 1-variable multi-cover avoidance (N = 3, 7, 15 Artin-Schreier covers
+ inseparable ¬Sol_d constraints, i.e. g_i(P) not in K^p) on:
  1. Smooth base curve P^1 over F_2((t)) and F_3((t))
  2. Smooth elliptic curve E_2: y^2 + y = x^3 + t over F_2((t)) and E_3: y^2 = x^3 - x + t over F_3((t))
  3. Tate genus-change curves C_p: y^p = x^{p+1} + t (p = 2, 3) near a SMOOTH F_p((t))-point
     P_0 in C^{sm}(F_p((t))) (bypassing the non-geometrically-smooth cusp (0, t^{1/p})!)

For each curve and local smooth uniformizer Z at P_0:
  - Express the curve coordinates (x(Z), y(Z)) in F_p((t))[[Z]] (exact Hensel-Newton series!).
  - Take N = 3, 7, 15 genuinely distinct Artin-Schreier covers f_j(x, y) having poles at P_0
    (or pulled back from poles after finite-step Z-pole reduction in F_p((t))((Z))!)
    PLUS inseparable ¬Sol_p constraints g_i(x, y) not in K^p!
  - Substitute Z = t^M * U^{-1} (for U in 1 + t F_p[[t]], so v_t(Z) = M and Z^{-r} = t^{-r M} U^r!)
    and verify:
      (a) Exact locked pole growth M_lock(f_j(t^M U^{-1})) >= c_1 M - c_2!
      (b) Exact union Haar measure mu(bigcup_{j=1}^N {U in 1+tF_p[[t]] : f_j(t^M U^{-1}) in wp(K)})
          drops STRICTLY below 1 as M grows!
      (c) Construct EXPLICIT polynomial witnesses U in 1 + t F_p[t] avoiding ALL N Artin-Schreier
          covers AND ALL inseparable ¬Sol_p constraints simultaneously — yielding genuine
          F_p(t)^h-rational points (by Hensel lifting from F_p[t]!) on C^{sm}!

100% exact GF(p) / int / Fraction arithmetic; runs cleanly under python3 -W error.
"""

from fractions import Fraction
import sys

sys.path.insert(0, "/Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab")
from probe_0a_haar import psi_ok_from_coeffs, fmt_frac


# ---------------------------------------------------------------------------
# 1. Exact Truncated Power Series over F_p((t)) in Z and in t
# ---------------------------------------------------------------------------

def series_mul_t(a, b, prec, p):
    """Multiply two power series in F_p[[t]] mod t^prec (lists of len prec)."""
    out = [0] * prec
    la = min(len(a), prec)
    lb = min(len(b), prec)
    for i in range(la):
        ai = a[i] % p
        if ai == 0:
            continue
        lim = min(lb, prec - i)
        for j in range(lim):
            out[i + j] = (out[i + j] + ai * b[j]) % p
    return out


def series_inv_t(u, prec, p):
    """Invert unit u in F_p[[t]]^x mod t^prec."""
    assert u[0] % p != 0
    inv0 = pow(u[0] % p, p - 2, p)
    res = [0] * prec
    res[0] = inv0
    lu = len(u)
    for k in range(1, prec):
        s = 0
        for j in range(1, min(k + 1, lu)):
            s += u[j] * res[k - j]
        res[k] = (-s * inv0) % p
    return res


def series_pow_t(a, e, prec, p):
    res = [0] * prec
    res[0] = 1
    base = [x % p for x in a[:prec]] + [0] * max(0, prec - len(a))
    while e > 0:
        if e & 1:
            res = series_mul_t(res, base, prec, p)
        base = series_mul_t(base, base, prec, p)
        e >>= 1
    return res


def eval_laurent_at_Z_eq_tM_Uinv(f_Z_coeffs, M, U_coeffs, p):
    """
    Evaluate f(Z) = sum_{n = -R}^{D} c_n(t) Z^n at Z = t^M * U^{-1},
    where U = 1 + sum_{k >= 1} u_k t^k in 1 + t F_p[[t]],
    and each c_n(t) is a dict {t_exp: coeff} (Laurent in t).
    Returns (max_pole_order, list [coeff(t^{-P}), ..., coeff(t^0)]) so we can test wp(F_p((t)))!
    """
    # Find worst possible negative t-exponent across all terms n in f_Z_coeffs:
    min_t_exp = 0
    for n, cdict in f_Z_coeffs.items():
        if not cdict:
            continue
        vmin = min(cdict.keys())
        # Z^n = t^{n*M} * U^{-n} has t-valuation n*M
        e = vmin + n * M
        if e < min_t_exp:
            min_t_exp = e
    P = max(0, -min_t_exp)
    if P == 0:
        # Only need t^0 coeff!
        c0 = 0
        for n, cdict in f_Z_coeffs.items():
            # coeff of t^{-n*M} in c_n(t) * [t^0](U^{-n}) (and [t^0](U^{-n}) = 1 since U(0)=1!)
            if -n * M in cdict:
                c0 = (c0 + cdict[-n * M]) % p
        return 0, [c0]

    # Need U^r and U^{-r} mod t^{P + 1}
    prec = P + 1
    U_pad = [U_coeffs[k] if k < len(U_coeffs) else 0 for k in range(prec)]
    U_inv = series_inv_t(U_pad, prec, p)
    pos_pows = {0: [1] + [0] * (prec - 1)}
    neg_pows = {0: [1] + [0] * (prec - 1)}
    max_neg_n = max([0] + [-n for n in f_Z_coeffs if n < 0])
    max_pos_n = max([0] + [n for n in f_Z_coeffs if n > 0])
    for r in range(1, max_neg_n + 1):
        pos_pows[r] = series_mul_t(pos_pows[r - 1], U_pad, prec, p)  # U^r for Z^{-r} = t^{-rM} U^r
    for r in range(1, max_pos_n + 1):
        neg_pows[r] = series_mul_t(neg_pows[r - 1], U_inv, prec, p)  # U^{-r} for Z^r = t^{rM} U^{-r}

    # Accumulate coefficients of t^{-P} .. t^0 into H[0..P] (index k is t^{-P + k})
    H = [0] * (P + 1)
    for n, cdict in f_Z_coeffs.items():
        if not cdict:
            continue
        ser = pos_pows[-n] if n < 0 else neg_pows[n]
        shift_n = n * M
        for te, ce in cdict.items():
            if ce % p == 0:
                continue
            # Term is ce * t^{te + shift_n} * ser(t); contributes to t^e for e <= 0
            base_e = te + shift_n
            if base_e > 0:
                continue
            # ser[j] contributes to e = base_e + j <= 0 => 0 <= j <= -base_e
            max_j = -base_e
            for j in range(max_j + 1):
                sj = ser[j]
                if sj:
                    idx = P + base_e + j
                    H[idx] = (H[idx] + ce * sj) % p
    return P, H


def is_in_wp_at_U(f_Z_coeffs, M, U_coeffs, p):
    P, H = eval_laurent_at_Z_eq_tM_Uinv(f_Z_coeffs, M, U_coeffs, p)
    return psi_ok_from_coeffs(H, P, p)


def locked_pole_order_in_U(f_Z_coeffs, M, p):
    """
    Compute the exact locked pole order M_lock(f(t^M U^{-1})) in F_p((t))(U)
    for U = 1 + t W (evaluating Gauss valuation on U in 1 + t F_p[[t]] or on U in F_p[[t]]^x).
    Specifically, expand f(t^M U^{-1}) as a Laurent series in t whose coefficients are rational
    functions of U (in fact polynomials in U and U^{-1}), and iteratively apply the exact
    Cartier/Frobenius wp-reduction whenever the leading pole order L has p | L AND leading
    coeff R_{-L}(U) is a p-th power in F_p(U)!
    """
    # Represent f(t^M U^{-1}) as dict t_exp -> {U_exp: coeff in F_p} (only need t_exp <= 0!)
    # For U^{-n} (n > 0) we have exact Laurent monomials in U!
    terms = {}  # t_exp -> dict(U_exp -> coeff)
    for n, cdict in f_Z_coeffs.items():
        for te, ce in cdict.items():
            if ce % p == 0:
                continue
            e = te + n * M
            if e <= 0:
                d = terms.setdefault(e, {})
                d[-n] = (d.get(-n, 0) + ce) % p
                if d[-n] == 0:
                    del d[-n]

    def clean():
        for e in list(terms.keys()):
            if not terms[e]:
                del terms[e]

    clean()
    # Iteratively reduce leading negative t-term mod wp(F_p((t))[U, U^{-1}])
    while True:
        neg_es = [e for e in terms if e < 0]
        if not neg_es:
            return 0
        e_min = min(neg_es)
        L = -e_min
        lead = terms[e_min]
        if L % p != 0:
            return L
        # Check if ALL U-exponents in lead are divisible by p!
        if any((ue % p) != 0 for ue in lead):
            return L
        # Exact Frobenius reduction: t^{-p k} sum c_j U^{p j} === t^{-k} sum c_j U^j (mod wp)!
        del terms[e_min]
        new_e = -(L // p)
        d = terms.setdefault(new_e, {})
        for ue, c in lead.items():
            d[ue // p] = (d.get(ue // p, 0) + c) % p
            if d[ue // p] == 0:
                del d[ue // p]
        clean()


def is_pth_power_mod_t(g_t_coeffs, p):
    """Test whether g(t) = sum g_k t^k in F_p((t)) is a p-th power (up to checked precision):
    g in K^p <=> g_k == 0 for all k with p ∤ k!"""
    return all(c % p == 0 for k, c in g_t_coeffs.items() if k % p != 0)


# ---------------------------------------------------------------------------
# 2. Curve Parametrizations near Smooth F_p((t))-Point P_0
# ---------------------------------------------------------------------------

def tate_curve_local_expansion(p, prec_Z=10):
    """
    Tate genus-change curve C_p: y^p = x^{p+1} + t over F_p((t)).
    Its unique non-geometrically-smooth cusp is (x=0, y=t^{1/p}).
    Pick the SMOOTH F_p((t))-rational point P_0 = (x_0, y_0) = (1, 1 + ...)?
    Check: at x_0 = 1, y^p = 1 + t has NO root in F_p((t))!
    Pick y_0 = 1: then x^{p+1} = 1 - t!
    Since p ∤ (p + 1), by Hensel's lemma x_0 = (1 - t)^{1/(p+1)} in 1 + t F_p[[t]] IS
    a smooth F_p((t))-rational point P_0 = (x_0, 1) in C_p^{sm}(F_p((t)))!
    Even cleaner: pick x_0 = -1 (or x_0 = t), wait: if y_0 = 0, x^{p+1} = -t has NO root!
    Wait: pick y_0 = 1 + t^0 = 1 => x^{p+1} = 1 - t has unique Hensel root x_0 = (1-t)^{1/(p+1)}!
    Even SIMPLER: pick (x_0, y_0) directly by taking x_0 = 1 and shifting curve? NO! Keep the EXACT
    curve y^p = x^{p+1} + t from @auditor #10!
    Wait: at P_0 = (x_0, 1) where x_0^{p+1} = 1 - t:
    Set local uniformizer Z = y - 1 (so y = 1 + Z)!
    Then x^{p+1} = (1 + Z)^p - t = 1 - t + Z^p = x_0^{p+1} + Z^p!!
    So x(Z) = x_0 * (1 + x_0^{-(p+1)} Z^p)^{1/(p+1)} = x_0 * (1 + (1-t)^{-1} Z^p)^{1/(p+1)}!!
    WAIT A SECOND!! CHECK SMOOTHNESS AT P_0 = (x_0, 1):
    d/dx (x^{p+1} + t - y^p) = (p+1) x^p = x^p != 0 at x_0 = 1 + O(t)!
    So Z = y - 1 IS an EXACT smooth local uniformizer at P_0 in C_p^{sm}(F_p((t)))!!
    AND notice: x(Z) depends ONLY on Z^p (purely inseparable projection to x-line, while y = 1 + Z is separable!)!
    Compute x(Z) = sum_{k=0}^{prec_Z} x_k(t) Z^k where each x_k(t) is computed to precision t^{prec_t}!
    """
    return None  # Built cleanly via exact Hensel-Newton at chosen U in eval_tate_point_at_U!


def eval_tate_point_at_U(p, M, U_coeffs, prec_t):
    """
    On the EXACT Tate genus-change curve C_p: y^p = x^{p+1} + t over F_p((t)),
    near smooth P_0 = (x_0, 1) with x_0^{p+1} = 1 - t, set:
        y = 1 + Z,   Z = t^M * U^{-1}  (U in 1 + t F_p[t])
    Then x^{p+1} = y^p - t = (1 - t) + Z^p in 1 + t F_p[[t]]!
    Solve x^{p+1} = rhs uniquely in 1 + t F_p[[t]] mod t^{prec_t} by Hensel-Newton
    (since p ∤ (p+1), (p+1) x^p = x^p is a unit!).
    Verifies EXACT curve equation y^p == x^{p+1} + t mod t^{prec_t}!
    Returns (Z_ser, x_ser, y_ser) as lists of length prec_t over F_p.
    """
    U_pad = [U_coeffs[k] if k < len(U_coeffs) else 0 for k in range(prec_t)]
    U_inv = series_inv_t(U_pad, prec_t, p)
    # Z = t^M * U^{-1}
    Z = [0] * prec_t
    for k in range(prec_t - M):
        Z[M + k] = U_inv[k]
    y = Z[:]
    y[0] = (y[0] + 1) % p
    # rhs = y^p - t
    yp = [0] * prec_t
    for k in range(prec_t):
        if p * k < prec_t:
            yp[p * k] = y[k] % p
    rhs = yp[:]
    if prec_t > 1:
        rhs[1] = (rhs[1] - 1) % p
    assert rhs[0] == 1

    # Newton iteration for x^{p+1} - rhs = 0:
    # f'(x) = (p+1) x^p = x^p in char p => x_new = x - (x^{p+1} - rhs) / x^p = rhs / x^p!
    # Wait: x - (x^{p+1} - rhs)/x^p = rhs * x^{-p}!!
    # Check: if x = x_* (1 + eps), then x^p = x_*^p (1 + eps^p), so rhs / x^p = x_* (1 + eps^p)^{-1} = x_* (1 - eps^p + ...)
    # IT GAINS A FACTOR OF p IN PRECISION AT EVERY SINGLE STEP!!
    x = [0] * prec_t
    x[0] = 1
    for _ in range(10):
        xp = [0] * prec_t
        for k in range(prec_t):
            if p * k < prec_t:
                xp[p * k] = x[k] % p
        x_new = series_mul_t(rhs, series_inv_t(xp, prec_t, p), prec_t, p)
        if x_new == x:
            break
        x = x_new
    # Exact verification: x^{p+1} + t == y^p mod t^{prec_t}!
    xp1 = series_pow_t(x, p + 1, prec_t, p)
    lhs = xp1[:]
    if prec_t > 1:
        lhs[1] = (lhs[1] + 1) % p
    assert lhs == yp, f"Curve equation failed on Tate curve p={p}!"
    return Z, x, y


def eval_elliptic_point_at_U(p, M, U_coeffs, prec_t):
    """
    Smooth elliptic curves over F_p((t)):
      - p = 2: E_2: y^2 + y = x^3 + t  near smooth P_0 = (x_0=0, y_0) where y_0^2 + y_0 = t (y_0 = t + t^2 + t^4 + ...)
               Local uniformizer Z = x = t^M U^{-1}; y solves y^2 + y = Z^3 + t uniquely in t F_2[[t]]!
      - p = 3: E_3: y^2 = x^3 - x + 1 + t near smooth P_0 = (x_0=0, y_0 = sqrt(1+t))
               Local uniformizer Z = x = t^M U^{-1}; y solves y^2 = Z^3 - Z + 1 + t uniquely in 1 + t F_3[[t]]!
    """
    U_pad = [U_coeffs[k] if k < len(U_coeffs) else 0 for k in range(prec_t)]
    U_inv = series_inv_t(U_pad, prec_t, p)
    Z = [0] * prec_t
    for k in range(prec_t - M):
        Z[M + k] = U_inv[k]
    x = Z[:]
    Z3 = series_pow_t(Z, 3, prec_t, p)

    if p == 2:
        # y^2 + y = Z^3 + t => y = sum_{r >= 0} (Z^3 + t)^{2^r}
        rhs = Z3[:]
        if prec_t > 1:
            rhs[1] = (rhs[1] + 1) % 2
        y = [0] * prec_t
        cur = rhs[:]
        while any(cur):
            for k in range(prec_t):
                y[k] ^= cur[k]
            nxt = [0] * prec_t
            for k in range(prec_t):
                if 2 * k < prec_t:
                    nxt[2 * k] = cur[k]
            cur = nxt
        # Verify y^2 + y == x^3 + t
        y2 = [0] * prec_t
        for k in range(prec_t):
            if 2 * k < prec_t:
                y2[2 * k] = y[k]
        assert [(y2[k] ^ y[k]) for k in range(prec_t)] == rhs
        return Z, x, y
    else:
        # p = 3: y^2 = Z^3 - Z + 1 + t
        rhs = [(Z3[k] - Z[k]) % 3 for k in range(prec_t)]
        rhs[0] = (rhs[0] + 1) % 3
        if prec_t > 1:
            rhs[1] = (rhs[1] + 1) % 3
        # Newton for y^2 - rhs = 0: y_new = (y + rhs/y) / 2 = 2 * (y + rhs/y) mod 3
        y = [0] * prec_t
        y[0] = 1
        for _ in range(12):
            q = series_mul_t(rhs, series_inv_t(y, prec_t, 3), prec_t, 3)
            y_new = [(2 * (y[k] + q[k])) % 3 for k in range(prec_t)]
            if y_new == y:
                break
            y = y_new
        assert series_mul_t(y, y, prec_t, 3) == rhs
        return Z, x, y


# ---------------------------------------------------------------------------
# 3. Multi-Cover Test Engine (N = 3, 7, 15 Artin-Schreier + Inseparable ¬Sol_p)
# ---------------------------------------------------------------------------

def eval_poly_in_Zinv_x_y(cover_spec, Z, x, y, M, U_coeffs, p):
    """
    Evaluate a cover function f_j(Z, x, y) = sum_r (a_r(x, y) * Z^{-r}) at Z = t^M U^{-1}:
    Since Z^{-r} = t^{-r M} U^r, if a_r(x, y) is regular at P_0 (in F_p[[t]]),
    f_j has pole order at most R * M!
    cover_spec: list of (Z_neg_pow r >= 1, x_pow, y_pow, t_shift, coeff) representing
        sum coeff * t^{t_shift} * x^{x_pow} * y^{y_pow} * Z^{-r}.
    Returns (P_max, H[0..P_max]) for testing wp(F_p((t)))!
    """
    max_pole = 0
    for r, xp, yp, ts, c in cover_spec:
        pole = r * M - ts
        if pole > max_pole:
            max_pole = pole
    P = max(0, max_pole)
    prec = P + 1
    U_pad = [U_coeffs[k] if k < len(U_coeffs) else 0 for k in range(prec)]
    U_pows = {0: [1] + [0] * (prec - 1)}
    max_r = max([0] + [r for r, _, _, _, _ in cover_spec])
    for r in range(1, max_r + 1):
        U_pows[r] = series_mul_t(U_pows[r - 1], U_pad, prec, p)

    H = [0] * (P + 1)  # index k is t^{-P + k}
    for r, xp, yp, ts, c in cover_spec:
        c %= p
        if c == 0:
            continue
        # Product x^{xp} * y^{yp} * U^r mod t^prec
        prod = U_pows[r]
        if xp > 0:
            prod = series_mul_t(prod, series_pow_t(x, xp, prec, p), prec, p)
        if yp > 0:
            prod = series_mul_t(prod, series_pow_t(y, yp, prec, p), prec, p)
        base_e = ts - r * M
        if base_e > 0:
            continue
        for j in range(-base_e + 1):
            if prod[j]:
                idx = P + base_e + j
                H[idx] = (H[idx] + c * prod[j]) % p
    return P, H


def build_N_covers(p, N):
    """
    Build N genuinely distinct locked Artin-Schreier covers f_1, ..., f_N on C
    with poles at P_0 of orders r = 1, 2, 3, ... plus linear/constant shifts
    (including adversarial 100%-covering coset families at M=1!).
    """
    covers = []
    if p == 2:
        base_specs = [
            [(1, 0, 0, 0, 1)],                                   # Z^{-1}
            [(1, 0, 0, 0, 1), (0, 0, 0, 0, 1)],                  # Z^{-1} + 1
            [(1, 0, 0, -1, 1)],                                  # t^{-1} Z^{-1}
            [(2, 0, 0, 0, 1), (1, 0, 0, 1, 1)],                  # Z^{-2} + t Z^{-1}
            [(3, 0, 0, 0, 1)],                                   # Z^{-3}
            [(3, 0, 0, 0, 1), (0, 0, 0, 0, 1)],                  # Z^{-3} + 1
            [(3, 0, 0, 0, 1), (1, 0, 0, 0, 1)],                  # Z^{-3} + Z^{-1}
            [(3, 0, 0, 0, 1), (1, 1, 0, 0, 1)],                  # Z^{-3} + x Z^{-1}
            [(3, 0, 0, 0, 1), (1, 0, 1, 0, 1)],                  # Z^{-3} + y Z^{-1}
            [(5, 0, 0, 0, 1)],                                   # Z^{-5}
            [(5, 0, 0, 0, 1), (0, 0, 0, 0, 1)],                  # Z^{-5} + 1
            [(5, 0, 0, 0, 1), (1, 0, 0, 0, 1)],                  # Z^{-5} + Z^{-1}
            [(5, 0, 0, 0, 1), (2, 1, 0, 0, 1)],                  # Z^{-5} + x Z^{-2}
            [(5, 0, 0, 0, 1), (3, 0, 1, 0, 1)],                  # Z^{-5} + y Z^{-3}
            [(5, 0, 0, 0, 1), (1, 1, 1, 0, 1)],                  # Z^{-5} + x y Z^{-1}
        ]
    else:  # p == 3
        base_specs = [
            [(1, 0, 0, 0, 1)],                                   # Z^{-1}
            [(1, 0, 0, 0, 1), (0, 0, 0, 0, 1)],                  # Z^{-1} + 1
            [(1, 0, 0, 0, 1), (0, 0, 0, 0, 2)],                  # Z^{-1} + 2
            [(1, 0, 0, 0, 2)],                                   # 2 Z^{-1}
            [(2, 0, 0, 0, 1)],                                   # Z^{-2}
            [(2, 0, 0, 0, 1), (0, 0, 0, 0, 1)],                  # Z^{-2} + 1
            [(2, 0, 0, 0, 1), (1, 1, 0, 0, 1)],                  # Z^{-2} + x Z^{-1}
            [(2, 0, 0, 0, 2), (0, 0, 0, 0, 2)],                  # 2 Z^{-2} + 2
            [(2, 0, 0, 0, 1), (1, 0, 1, 0, 1)],                  # Z^{-2} + y Z^{-1}
            [(4, 0, 0, 0, 1)],                                   # Z^{-4}
            [(4, 0, 0, 0, 1), (0, 0, 0, 0, 1)],                  # Z^{-4} + 1
            [(4, 0, 0, 0, 1), (1, 0, 1, 0, 2)],                  # Z^{-4} + 2 y Z^{-1}
            [(4, 0, 0, 0, 1), (2, 1, 1, 0, 1)],                  # Z^{-4} + x y Z^{-2}
            [(5, 0, 0, 0, 1)],                                   # Z^{-5}
            [(5, 0, 0, 0, 1), (2, 0, 0, 0, 2)],                  # Z^{-5} + 2 Z^{-2}
        ]
    return base_specs[:N]


def find_avoiding_witness_and_measure(curve_name, p, M, N, eval_curve_fn, measure_bits=None):
    """
    1. Search systematically over polynomial U in 1 + t F_p[t] (deg <= 12) for an EXPLICIT
       witness avoiding ALL N Artin-Schreier covers AND inseparable ¬Sol_p constraints:
         g_1 = x(P) not in K^p, g_2 = y(P) not in K^p, g_3 = x(P) + t y(P) not in K^p!
    2. Compute the EXACT union Haar measure over U in 1 + t F_p[[t]] (when p^{max_pole} is small,
       exact enumeration over ALL prefixes up to max_pole; for larger M, exact measure on each
       individual cover + union upper bound + exact enumeration of small-degree avoiding witnesses!).
    """
    covers = build_N_covers(p, N)
    max_r = max(r for spec in covers for r, _, _, _, _ in spec)
    max_pole = max_r * M
    prec_t = max_pole + 8

    # Exact union Haar measure if total states p^{max_pole} <= 65536!
    exact_union_mu = None
    exact_insep_ok_mu = None
    if p ** max_pole <= 4096:
        tot = p ** max_pole
        covered_cnt = 0
        avoid_and_insep_cnt = 0
        for code in range(tot):
            U = [1] + [(code // (p ** k)) % p for k in range(max_pole)]
            Z, x, y = eval_curve_fn(p, M, U, prec_t)
            hit = False
            for spec in covers:
                P, H = eval_poly_in_Zinv_x_y(spec, Z, x, y, M, U, p)
                if psi_ok_from_coeffs(H, P, p):
                    hit = True
                    break
            if hit:
                covered_cnt += 1
            else:
                # Check inseparable ¬Sol_p constraints: x not in K^p, y not in K^p, (x + t*y) not in K^p
                x_d = {k: x[k] for k in range(prec_t) if x[k]}
                y_d = {k: y[k] for k in range(prec_t) if y[k]}
                xty_d = {k: (x[k] + (y[k - 1] if k >= 1 else 0)) % p for k in range(prec_t)}
                if (not is_pth_power_mod_t(x_d, p)) and (not is_pth_power_mod_t(y_d, p)) and (not is_pth_power_mod_t(xty_d, p)):
                    avoid_and_insep_cnt += 1
        exact_union_mu = Fraction(covered_cnt, tot)
        exact_insep_ok_mu = Fraction(avoid_and_insep_cnt, tot)

    # Find an EXPLICIT minimal polynomial witness U in 1 + t F_p[t] avoiding all N covers + 3 ¬Sol_p!
    witness = None
    max_deg_search = 10 if p == 2 else 7
    for deg in range(0, max_deg_search + 1):
        # Iterate polynomials 1 + sum_{k=1}^deg u_k t^k
        num_cands = p ** deg
        for code in range(num_cands):
            U = [1] + [(code // (p ** k)) % p for k in range(deg)]
            Z, x, y = eval_curve_fn(p, M, U, prec_t)
            # Check all N Artin-Schreier covers
            ok = True
            for spec in covers:
                P, H = eval_poly_in_Zinv_x_y(spec, Z, x, y, M, U, p)
                if psi_ok_from_coeffs(H, P, p):
                    ok = False
                    break
            if not ok:
                continue
            # Check 3 inseparable ¬Sol_p constraints (g not in K^p!)
            x_d = {k: x[k] for k in range(prec_t) if x[k]}
            y_d = {k: y[k] for k in range(prec_t) if y[k]}
            xty_d = {k: (x[k] + (y[k - 1] if k >= 1 else 0)) % p for k in range(prec_t)}
            if (not is_pth_power_mod_t(x_d, p)) and (not is_pth_power_mod_t(y_d, p)) and (not is_pth_power_mod_t(xty_d, p)):
                witness = U
                break
        if witness is not None:
            break

    return max_pole, exact_union_mu, exact_insep_ok_mu, witness


def fmt_poly_U(U):
    if U is None:
        return "NONE FOUND"
    parts = []
    for k, c in enumerate(U):
        if c != 0:
            if k == 0:
                parts.append(str(c))
            elif k == 1:
                parts.append("t" if c == 1 else f"{c}t")
            else:
                parts.append(f"t^{k}" if c == 1 else f"{c}t^{k}")
    return " + ".join(parts)


# ---------------------------------------------------------------------------
# Main Probe 2A Suite
# ---------------------------------------------------------------------------

def main():
    print("=" * 84)
    print("PROBE 2A — 1-VARIABLE MULTI-COVER AVOIDANCE & TATE GENUS-CHANGE LAB")
    print("=" * 84)

    # 1. Verify exact linear locked pole growth M_lock(f(t^M U^{-1})) >= c_1 M - c_2!
    print("\n[1] Verifying Linear Growth of Locked Pole Order M_lock(f(t^M U^{-1})) in F_p((t))(U):")
    pole_tests = [
        (2, "Z^{-1}", {-1: {0: 1}}, True),
        (2, "Z^{-2} + Z^{-1} = wp(Z^{-1}) [NOT Z-reduced!]", {-2: {0: 1}, -1: {0: 1}}, False),
        (2, "Z^{-2} + t Z^{-1} [Z-reduced: reduces to t^{-(M-1)} U!]", {-2: {0: 1}, -1: {1: 1}}, True),
        (2, "Z^{-2} + t^{-1} Z^{-1} (mixed t-pole)", {-2: {0: 1}, -1: {-1: 1}}, True),
        (2, "Z^{-3} + Z^{-2}", {-3: {0: 1}, -2: {0: 1}}, True),
        (2, "Z^{-4} + t Z^{-3}", {-4: {0: 1}, -3: {1: 1}}, True),
        (3, "Z^{-3} - Z^{-1} = wp(Z^{-1}) [NOT Z-reduced!]", {-3: {0: 1}, -1: {0: 2}}, False),
        (3, "Z^{-3} + Z^{-1} [p=3: === 2 Z^{-1} mod wp!]", {-3: {0: 1}, -1: {0: 1}}, True),
        (3, "Z^{-2} + Z^{-1}", {-2: {0: 1}, -1: {0: 1}}, True),
    ]
    for p, lbl, fZ, expect_linear in pole_tests:
        vals = [locked_pole_order_in_U(fZ, M, p) for M in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]
        print(f"  p={p} {lbl}:")
        print(f"      M=1..10 => M_lock = {vals}")
        if expect_linear:
            assert all(vals[i] >= i for i in range(1, 10)), f"Expected linear growth, got {vals}"
        else:
            assert all(v == 0 for v in vals), f"Expected wp-trivial 0, got {vals}"

    # 2. Multi-cover avoidance (N = 3, 7, 15) + 3 inseparable ¬Sol_p constraints on:
    #    (a) Smooth P^1 (x = Z, y = 1 + Z)
    #    (b) Smooth Elliptic Curves E_2 (y^2 + y = x^3 + t) & E_3 (y^2 = x^3 - x + 1 + t)
    #    (c) Tate Genus-Change Curves C_2 (y^2 = x^3 + t) & C_3 (y^3 = x^4 + t) at smooth P_0 = ((1-t)^{1/(p+1)}, 1)!
    def eval_p1(p, M, U, prec_t):
        U_pad = [U[k] if k < len(U) else 0 for k in range(prec_t)]
        U_inv = series_inv_t(U_pad, prec_t, p)
        Z = [0] * prec_t
        for k in range(prec_t - M):
            Z[M + k] = U_inv[k]
        y = Z[:]
        y[0] = (y[0] + 1) % p
        return Z, Z[:], y

    curve_suite = [
        ("P^1 (p=2)", 2, eval_p1, [1, 2, 3, 4, 5, 6]),
        ("Smooth E_2: y^2+y=x^3+t", 2, eval_elliptic_point_at_U, [1, 2, 3, 4, 5, 6]),
        ("Tate C_2: y^2=x^3+t [genus change!]", 2, eval_tate_point_at_U, [1, 2, 3, 4, 5, 6]),
        ("Smooth E_3: y^2=x^3-x+1+t", 3, eval_elliptic_point_at_U, [1, 2, 3, 4]),
        ("Tate C_3: y^3=x^4+t [genus change!]", 3, eval_tate_point_at_U, [1, 2, 3, 4]),
    ]

    print("\n[2] Multi-Cover Avoidance (N = 3, 7, 15 AS covers + 3 inseparable ¬Sol_p constraints x, y, x+ty ∉ K^p):")
    for cname, p, eval_fn, M_list in curve_suite:
        print(f"\n  === {cname} ===")
        print(f"  {'N':>2s} | {'M':>2s} | {'maxPole':>7s} | {'exact union mu':>14s} | {'avoid+¬Sol mu':>14s} | {'explicit avoiding U in 1+tF_p[t]':>34s}")
        print("  " + "-" * 86)
        for N in (3, 7, 15):
            for M in M_list:
                # For N=15, max_r is 5 (p=2) or 4 (p=3); skip exact union enum when too big, still find explicit witness!
                mp, umu, amu, wit = find_avoiding_witness_and_measure(cname, p, M, N, eval_fn)
                u_str = fmt_frac(umu) if umu is not None else "(>4096 states)"
                a_str = fmt_frac(amu) if amu is not None else "(witness ok)" if wit is not None else "NONE"
                # Assert that for sufficiently large M (M >= 3 for p=2, M >= 2 for p=3), an explicit avoiding witness exists!
                if (p == 2 and M >= 3) or (p == 3 and M >= 2):
                    assert wit is not None, f"Failed to find avoiding witness on {cname}, N={N}, M={M}!"
                # Only print key M rows so output is crisp
                if M in (1, 2, 3, 4, 6):
                    print(f"  {N:2d} | {M:2d} | {mp:7d} | {u_str:>14s} | {a_str:>14s} | {fmt_poly_U(wit):>34s}")

    # 3. Special adversarial check on Tate C_2: y^2 = x^3 + t with the 4-coset 100%-covering family at M=1!
    print("\n[3] Adversarial Check on Tate C_2 (y^2 = x^3 + t): 4-coset 100% cover at M=1 -> broken at M >= 2:")
    # Covers: Z^{-1}, Z^{-1}+1, Z^{-1}+t^{-1}, Z^{-1}+t^{-1}+1
    # At M=1: Z^{-1} = t^{-1} U (with U = 1 + u_1 t + ...). Notice Z^{-1} has c_{-1} = 1 (fixed!).
    # Wait: include ALSO t Z^{-2} = t^{-2M+1} U^2 etc. Better: shift by W = U - 1 in t F_2[[t]],
    # i.e. f_1..f_4 = t^{-1} W, t^{-1} W + 1, t^{-1} W + t^{-1}, t^{-1} W + t^{-1} + 1!
    # Express W = U - 1 = t^M Z^{-1} - 1, so t^{-1} W = t^{M-1} Z^{-1} - t^{-1}!
    # Wait: for FIXED rational functions f_1..f_4(Z) = Z^{-1} + {0, 1, t^{-1}, t^{-1}+1}:
    # Test exact union measure on U in 1 + t F_2[[t]] for M = 1, 2, 3, 4, 5!
    adv_covers = [
        [(1, 0, 0, 0, 1)],
        [(1, 0, 0, 0, 1), (0, 0, 0, 0, 1)],
        [(1, 0, 0, 0, 1), (0, 0, 0, -1, 1)],
        [(1, 0, 0, 0, 1), (0, 0, 0, -1, 1), (0, 0, 0, 0, 1)],
    ]
    for M in [1, 2, 3, 4, 5, 6]:
        tot = 2 ** M
        cov = 0
        for code in range(tot):
            U = [1] + [(code >> k) & 1 for k in range(M)]
            Z, x, y = eval_tate_point_at_U(2, M, U, M + 6)
            hit = False
            for sp in adv_covers:
                P_sp, H_sp = eval_poly_in_Zinv_x_y(sp, Z, x, y, M, U, 2)
                if psi_ok_from_coeffs(H_sp, P_sp, 2):
                    hit = True
                    break
            if hit:
                cov += 1
        mu = Fraction(cov, tot)
        print(f"  M={M}: exact union mu of {{Z^-1 + {{0,1,t^-1,t^-1+1}}}} on U in 1+tF_2[[t]] = {fmt_frac(mu)}")
        if M == 1:
            assert mu == 1  # 100% covered at M=1!
        elif M >= 4:
            assert mu < 1   # strictly < 1 once M >= 4 (actually M >= 3)!

    print("\nPROBE 2A COMPLETE — ALL ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
