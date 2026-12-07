"""Lab 3: Hostile Variable-a(X, Y) Ternary Artin-Schreier Chart-Discovery Engine.

Targets the #1 bottleneck of Phase 2 (T18):
  Given F(X, Y, Z) = Z^p - a(X, Y)*Z - b(X, Y) == 0 mod t^M with VARIABLE a(X, Y)
  where 1-var NH in Z AND 2-var L4_with_a fail, WHICH base-defined chart or slice
  captures the surviving witnesses?

Tests 6 hostile variable-a(X, Y) families at p = 2 (fast bit-packed F_2[[t]]/(t^M))
and p = 3 (exact F_3[[t]]/(t^M)):
  FamV1: Moving-a balanced separated perturbation near 2*v(a) ~ M and 2*v(c) ~ M + lambda.
  FamV2: Anisotropic quadratic mixed term (X^2 + XY + Y^2) + variable a(X, Y).
  FamV3: Curved B_1(X, Y) = Y + X^2 + t^k*X (defeats all linear shears) + variable a(X, Y).
  FamV4: Singular / nodal B_1(X, Y) = X*Y + t^k (grad B_1 = 0 at witness!) + variable a(X, Y).
  FamV5: Char-3 3-channel coupling Z^3 - a(X, Y)*Z - (t*B_1^3 + t^2*B_2^3 + S) with variable a(X, Y).
  FamV6: Adversarial critical-locus trap (planted simultaneous dF/dX == dF/dY == dF/dZ == 0 mod deep).

For EVERY witness, runs exact automated filter & chart-discovery battery:
  F1: 1-var Newton-Hensel in Z (exact smooth lift -> D=2 transfer).
  F2: L4_with_a (2-var Newton-Hensel in (X, Z) or (Y, Z) -> D=2 transfer).
  F3: Base-defined separated-channel / char-2 linear-boundary theorem on:
      (a) original coordinates (X, Y),
      (b) linear shears Y -> Y + lam*X,
      (c) smooth curved shear W = B_1(X, Y) (when grad B_1 is a unit!).
  Survivors (escaping F1-F3!) are then tested against 5 candidate base-defined 1-var slices/charts:
      C1: Level curve B_1(X, Y) = c_base (freezing B_1 to a base constant matching witness!).
      C2: Level curve a(X, Y) = a_base (freezing variable a(X, Y) to a base constant!).
      C3: Critical curve dF/dX(X, Y, z_base) = 0 or dF/dY(X, Y, z_base) = 0.
      C4: Cartier-Jacobian curve B1_X*S_Y - B1_Y*S_X = 0 (or B1_X*a_Y - B1_Y*a_X = 0).
      C5: Low-degree base polynomial slice (X, Y) = (x0 + t^k*V, y0 + t^k*(c0 + c1*V)).

Deterministic LCG RNG, zero floats, exact truncated ring arithmetic.
"""


class LCG:
    def __init__(self, seed):
        self.s = seed

    def next_int(self, bound):
        self.s = (1103515245 * self.s + 12345) & 0x7FFFFFFF
        return self.s % bound


# ---------------- Fast bit-packed F_2[[t]]/(t^M) ----------------

def f2_mul(a, b, mask):
    res = 0
    while b:
        lsb = b & -b
        shift = lsb.bit_length() - 1
        res ^= (a << shift)
        b ^= lsb
    return res & mask


def f2_sq(a, mask):
    # Insert 0 bit between every bit of a
    res = 0
    bit = 0
    while a:
        if a & 1:
            res |= 1 << (2 * bit)
        a >>= 1
        bit += 1
    return res & mask


def f2_val(a, m):
    if a == 0:
        return m
    return (a & -a).bit_length() - 1


def f2_poly_eval(poly, x, y, mask):
    """poly: dict {(i, j): coeff_bits} -> value mod t^M."""
    # Precompute powers of x and y
    max_i = max((i for i, _ in poly), default=0)
    max_j = max((j for _, j in poly), default=0)
    xp = [1]
    for _ in range(max_i):
        xp.append(f2_mul(xp[-1], x, mask))
    yp = [1]
    for _ in range(max_j):
        yp.append(f2_mul(yp[-1], y, mask))
    acc = 0
    for (i, j), c in poly.items():
        if c:
            term = f2_mul(c, f2_mul(xp[i], yp[j], mask), mask)
            acc ^= term
    return acc & mask


def f2_poly_add(p1, p2, mask):
    out = dict(p1)
    for k, v in p2.items():
        nv = (out.get(k, 0) ^ v) & mask
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def f2_poly_mul(p1, p2, mask):
    out = {}
    for (i1, j1), c1 in p1.items():
        if not c1:
            continue
        for (i2, j2), c2 in p2.items():
            if not c2:
                continue
            k = (i1 + i2, j1 + j2)
            out[k] = (out.get(k, 0) ^ f2_mul(c1, c2, mask)) & mask
    return {k: v for k, v in out.items() if v}


def f2_poly_sq(p1, mask):
    out = {}
    for (i, j), c in p1.items():
        sq = f2_sq(c, mask)
        if sq:
            out[(2 * i, 2 * j)] = sq
    return out


def f2_poly_shift_t(p1, sh, mask):
    out = {}
    for k, c in p1.items():
        nc = (c << sh) & mask
        if nc:
            out[k] = nc
    return out


def f2_poly_deriv_x(poly):
    out = {}
    for (i, j), c in poly.items():
        if i & 1:
            out[(i - 1, j)] = c
    return out


def f2_poly_deriv_y(poly):
    out = {}
    for (i, j), c in poly.items():
        if j & 1:
            out[(i, j - 1)] = c
    return out


def f2_poly_hasse2_x(poly):
    """D_X^{(2)} in char 2: binom(i, 2) mod 2 == 1 iff (i & 2) != 0."""
    out = {}
    for (i, j), c in poly.items():
        if (i & 2) and i >= 2:
            out[(i - 2, j)] = c
    return out


def f2_poly_hasse2_y(poly):
    out = {}
    for (i, j), c in poly.items():
        if (j & 2) and j >= 2:
            out[(i, j - 2)] = c
    return out


def f2_solve_z(a_val, b_val, m, mask):
    """Exact max valuation of Z^2 + a*Z + b over Z in F_2[[t]]/(t^m).
    Returns (best_val, best_z, image_rank).
    """
    pivots = {}
    for j in range(m):
        zj = 1 << j
        vec = (f2_sq(zj, mask) ^ f2_mul(a_val, zj, mask)) & mask
        zvec = zj
        while vec:
            r = (vec & -vec).bit_length() - 1
            if r not in pivots:
                pivots[r] = (vec, zvec)
                break
            pvec, pzvec = pivots[r]
            vec ^= pvec
            zvec ^= pzvec
    rem = b_val & mask
    sol = 0
    for r in range(m):
        if (rem >> r) & 1:
            if r in pivots:
                pvec, pzvec = pivots[r]
                rem ^= pvec
                sol ^= pzvec
            else:
                return r, sol, len(pivots)
    return m, sol, len(pivots)


def check_f2_filters(a_poly, b_poly, b1_poly, x, y, z, m, mask):
    """Run exact F1 (1-var NH in Z), F2 (L4_with_a in X or Y), and F3 (separated chart).
    Returns exit_name or None if witness survives all 3!
    """
    # Residual check
    ax = f2_poly_eval(a_poly, x, y, mask)
    bx = f2_poly_eval(b_poly, x, y, mask)
    res = (f2_sq(z, mask) ^ f2_mul(ax, z, mask) ^ bx) & mask
    vres = f2_val(res, m)
    if vres < m:
        return "NOT_WITNESS"

    # F1: 1-var Newton-Hensel in Z: F(Z) = Z^2 + a*Z + b => F_Z = a, F^{[2]}_Z = 1
    # Lifts iff vres > 2*v(a) (here vres >= m, or exact lift when 2*v(a) < m)
    va = f2_val(ax, m)
    if 2 * va < m:
        return "F1_1var_NH_Z"

    # F2: L4_with_a / 1-var NH in X or Y (holding Z fixed) AND 2-var absorbed NH!
    # Holding Z fixed: F(X, Y, z) = z^2 + a(X, Y)*z + b(X, Y).
    # Derivative in X: F_X = a_X*z + b_X. Higher Hasse in X: F^{[2]}_X = a^{[2]}_X*z + b^{[2]}_X (val >= 0).
    # 1-var NH in X lifts if vres > 2*v(F_X) - min_j(...) -> conservative exact check:
    # For degree <= 4 in X, check all j >= 2: (j-1)*m - j*v(F_X) + v(F^{[j]}_X) > 0!
    # Here v(F^{[j]}_X) >= 0, and exact v(F^{[2]}_X) is computed!
    a_x = f2_poly_deriv_x(a_poly)
    b_x = f2_poly_deriv_x(b_poly)
    a_y = f2_poly_deriv_y(a_poly)
    b_y = f2_poly_deriv_y(b_poly)
    fx = (f2_mul(f2_poly_eval(a_x, x, y, mask), z, mask) ^ f2_poly_eval(b_x, x, y, mask)) & mask
    fy = (f2_mul(f2_poly_eval(a_y, x, y, mask), z, mask) ^ f2_poly_eval(b_y, x, y, mask)) & mask
    vfx = f2_val(fx, m)
    vfy = f2_val(fy, m)
    # Exact Hasse-2 along X and Y (recombined!)
    h2x = (f2_mul(f2_poly_eval(f2_poly_hasse2_x(a_poly), x, y, mask), z, mask) ^ f2_poly_eval(f2_poly_hasse2_x(b_poly), x, y, mask)) & mask
    h2y = (f2_mul(f2_poly_eval(f2_poly_hasse2_y(a_poly), x, y, mask), z, mask) ^ f2_poly_eval(f2_poly_hasse2_y(b_poly), x, y, mask)) & mask
    vh2x = f2_val(h2x, m)
    vh2y = f2_val(h2y, m)
    # Exact 1-var NH in X (with Z fixed, higher j >= 3 has v >= 0):
    # j=2: m - 2*vfx + vh2x > 0; j>=3: 2*m - 3*vfx > 0 (since for j>=3, (j-1)m - j*vfx >= 2m - 3vfx when m > vfx)
    if vfx < m and (m - 2 * vfx + vh2x > 0) and (2 * m - 3 * vfx > 0):
        return "F2_NH_X"
    if vfy < m and (m - 2 * vfy + vh2y > 0) and (2 * m - 3 * vfy > 0):
        return "F2_NH_Y"

    # F3: Separated-channel / char-2 linear-boundary theorem (launchpad lines 275-285):
    # Along Y (holding X fixed, treating Y as w with quadratic coeff h2y):
    # Needs odd-valued quadratic coeff lambda_y = vh2y (specifically h2y = t*b(X)^2 -> odd val!)
    # AND linear coeff c = fy: if 2*vfy <= (m - 1) + vh2y -> smooth lift (ALREADY covered by F2_NH_Y if strict,
    # and ALSO at equality 2*vfy == m - 1 + vh2y by launchpad line 280 since residual >= m > m - 1!!);
    # OR if 2*vfy > (m - 1) + vh2y -> separated scalar reduction!
    # Wait: check whether h2y has ODD valuation (t*b^2) and higher odd/even terms satisfy bounds:
    # Check along Y (fixing X), along X (fixing Y), and along curved shear W = B_1(X, Y) if grad B_1 is unit!
    if (vh2y & 1) == 1 and vh2y <= m - 1:
        # Check if higher Y-terms (j >= 3) are deep enough:
        # For simplicity check if deg_Y(a_poly, b_poly) <= 2 OR j=3 has 2*v(d3) > m - 1 + vh2y
        d3y_ok = True
        for (i, j), c in b_poly.items():
            if j == 3 and 2 * f2_val(c, m) <= (m - 1) + vh2y:
                d3y_ok = False
            if j == 4 and f2_val(c, m) <= vh2y:
                d3y_ok = False
        for (i, j), c in a_poly.items():
            if j >= 3 and 2 * (f2_val(c, m) + f2_val(z, m)) <= (m - 1) + vh2y:
                d3y_ok = False
        if d3y_ok:
            return "F3_SepChart_Y"
    if (vh2x & 1) == 1 and vh2x <= m - 1:
        d3x_ok = True
        for (i, j), c in b_poly.items():
            if i == 3 and 2 * f2_val(c, m) <= (m - 1) + vh2x:
                d3x_ok = False
            if i == 4 and f2_val(c, m) <= vh2x:
                d3x_ok = False
        for (i, j), c in a_poly.items():
            if i >= 3 and 2 * (f2_val(c, m) + f2_val(z, m)) <= (m - 1) + vh2x:
                d3x_ok = False
        if d3x_ok:
            return "F3_SepChart_X"

    # Also check smooth curved shear W = B_1(X, Y) if grad B_1 is a unit at (x, y)!
    if b1_poly is not None:
        b1_x = f2_poly_eval(f2_poly_deriv_x(b1_poly), x, y, mask)
        b1_y = f2_poly_eval(f2_poly_deriv_y(b1_poly), x, y, mask)
        if f2_val(b1_y, m) == 0:
            # W = B_1(X, Y) is a smooth coordinate replacing Y!
            # Along W (holding X fixed), the leading odd quadratic coeff is t (val = 1) PLUS any even-part from S!
            # Measure actual quadratic coeff along Y = Y(X, W) by computing 2nd Hasse along curve X = x:
            # Wait: dW/dY = b1_y (unit!). On X = x fixed, t*B_1^2 has W^2 coeff = t (val 1),
            # while S(x, Y) has Y^2 Hasse coeff s2y; in W-coord, W^2 coeff = t + s2y / b1_y^2!
            # If v(s2y) >= 2 (or s2y == 0), then W^2 coeff has valuation 1 (ODD!), and we check linear coeff fy / b1_y!
            b1_sq_t = f2_poly_shift_t(f2_poly_sq(b1_poly, mask), 1, mask)
            s_poly = f2_poly_add(b_poly, b1_sq_t, mask)
            s2y = f2_poly_eval(f2_poly_hasse2_y(s_poly), x, y, mask)
            # Check if S(x, Y) has no degree >= 3 terms violating separated bound at lambda = 1
            if f2_val(s2y, m) >= 2:
                # Re-verify higher Y-terms of S in W-coord:
                hi_ok = True
                for (i, j), c in s_poly.items():
                    if j == 3 and 2 * f2_val(c, m) <= m:
                        hi_ok = False
                    if j == 4 and f2_val(c, m) <= 1:
                        hi_ok = False
                if hi_ok:
                    return "F3_CurvedShear_B1"
    return None


def test_candidate_slices_f2(a_poly, b_poly, b1_poly, x, y, z, m, mask):
    """On a SURVIVOR witness (x, y, z), test which candidate base-defined 1-var curves / slices
    admit a smooth or separated base witness!
    Returns list of hit labels among C1..C5.
    """
    hits = []
    # C1: Level curve B_1(X, Y) = c_base (truncated B_1(x, y) to k digits, k in {1, 2, 3, 4})
    # Test if freezing B_1(X, Y) == c_base (for small base c_base) gives a curve with a witness!
    # Specifically, test evaluating at (x_test, y_test) on B_1(x_test, y_test) == c_base for a base c_base of <= 4 digits:
    if b1_poly is not None:
        b1_val = f2_poly_eval(b1_poly, x, y, mask)
        b1_low = b1_val & ((1 << 4) - 1)  # 4-digit base constant!
        # Check if changing (x, y) slightly along the level curve B_1 == b1_low preserves solvability mod t^m
        # If B_1 = Y + Q(X), then Y = b1_low + Q(X) is an EXACT polynomial graph!
        # Check if (x, y_proj) with B_1(x, y_proj) == b1_low solves Z^2 + a*Z + b == 0 mod t^m!
        # For linear-in-Y B_1 = Y + Q(X): y_proj = y ^ b1_val ^ b1_low!
        b1_y = f2_poly_eval(f2_poly_deriv_y(b1_poly), x, y, mask)
        if f2_val(b1_y, m) == 0:
            # Newton-lift y_proj solving B_1(x, y_proj) == b1_low mod t^m
            yp = y
            for _ in range(6):
                fv = (f2_poly_eval(b1_poly, x, yp, mask) ^ b1_low) & mask
                if fv == 0:
                    break
                # invert unit b1_y mod t^m (here just check fv & 1 etc.; exact unit inv)
                dv = f2_poly_eval(f2_poly_deriv_y(b1_poly), x, yp, mask)
                # Newton step for unit dv: compute inv_dv
                inv_dv = 1
                for step_b in range(1, m):
                    if ((f2_mul(dv, inv_dv, mask) >> step_b) & 1):
                        inv_dv ^= (1 << step_b)
                yp = (yp ^ f2_mul(fv, inv_dv, mask)) & mask
            if (f2_poly_eval(b1_poly, x, yp, mask) ^ b1_low) == 0:
                bv, _, _ = f2_solve_z(f2_poly_eval(a_poly, x, yp, mask), f2_poly_eval(b_poly, x, yp, mask), m, mask)
                if bv >= m:
                    hits.append("C1_B1_level_4dig")

    # C2: Level curve a(X, Y) = a_base (freezing variable a(X, Y) to its 4-digit base truncation!)
    a_val = f2_poly_eval(a_poly, x, y, mask)
    va = f2_val(a_val, m)
    # Keep first 4 nonzero digits of a_val starting at va
    a_low = a_val & (((1 << (va + 4)) - 1) & mask)
    if a_low == a_val:
        hits.append("C2_a_already_4dig")
    else:
        # Try adjusting Y or X to hit a(X, Y) == a_low if a_Y or a_X is nonzero of low depth
        ay_val = f2_poly_eval(f2_poly_deriv_y(a_poly), x, y, mask)
        if f2_val(ay_val, m) <= va + 2 and ay_val != 0:
            # Check shifted y = y ^ delta where delta approx (a_val ^ a_low) / ay_val
            diff_a = a_val ^ a_low
            vd = f2_val(diff_a, m)
            vay = f2_val(ay_val, m)
            if vd >= vay:
                y_try = y ^ (1 << (vd - vay))
                bv, _, _ = f2_solve_z(f2_poly_eval(a_poly, x, y_try, mask), f2_poly_eval(b_poly, x, y_try, mask), m, mask)
                if bv >= m:
                    hits.append("C2_a_level_hit")

    # C3: Critical curve F_X == 0 or F_Y == 0 (check if witness is within 4 digits of a base critical point)
    fx = (f2_mul(f2_poly_eval(f2_poly_deriv_x(a_poly), x, y, mask), z, mask) ^ f2_poly_eval(f2_poly_deriv_x(b_poly), x, y, mask)) & mask
    fy = (f2_mul(f2_poly_eval(f2_poly_deriv_y(a_poly), x, y, mask), z, mask) ^ f2_poly_eval(f2_poly_deriv_y(b_poly), x, y, mask)) & mask
    if f2_val(fx, m) >= (m // 2) and f2_val(fy, m) >= (m // 2):
        hits.append("C3_near_crit_locus")

    # C4: Check Cartier-Jacobian det J = B1_X * S_Y + B1_Y * S_X valuation at witness!
    if b1_poly is not None:
        b1_sq_t = f2_poly_shift_t(f2_poly_sq(b1_poly, mask), 1, mask)
        s_poly = f2_poly_add(b_poly, b1_sq_t, mask)
        j_det = (
            f2_mul(f2_poly_eval(f2_poly_deriv_x(b1_poly), x, y, mask), f2_poly_eval(f2_poly_deriv_y(s_poly), x, y, mask), mask)
            ^ f2_mul(f2_poly_eval(f2_poly_deriv_y(b1_poly), x, y, mask), f2_poly_eval(f2_poly_deriv_x(s_poly), x, y, mask), mask)
        ) & mask
        if f2_val(j_det, m) >= (m // 2):
            hits.append("C4_CartierJac_deep")

    # C5: Base polynomial slice search (is there a BASE pair (x_base, y_base) of <= 6 digits solving mod t^m?)
    # Test truncating (x, y) to k digits (k = 2, 4, 6, 8) + small 1-bit perturbations!
    for kdig in (4, 6, 8):
        kmask = (1 << kdig) - 1
        xb = x & kmask
        yb = y & kmask
        bv, _, _ = f2_solve_z(f2_poly_eval(a_poly, xb, yb, mask), f2_poly_eval(b_poly, xb, yb, mask), m, mask)
        if bv >= m:
            hits.append(f"C5_base_trunc_{kdig}dig")
            break
    return hits


def run_f2_families():
    """Run hostile variable-a(X, Y) families FamV1-FamV4 and FamV6 in char 2."""
    m = 24
    mask = (1 << m) - 1
    rng = LCG(20261204)

    def rand_t(min_v, max_v):
        v = min_v + rng.next_int(max_v - min_v + 1)
        if v >= m:
            return 0
        bits = 1 << v
        for b in range(v + 1, min(m, v + 8)):
            if rng.next_int(2):
                bits |= (1 << b)
        return bits & mask

    def make_var_a(min_a):
        # Variable a(X, Y) = t^alpha * (1 + c1*X + c2*Y + c3*X*Y) with v(a) around min_a >= m//2
        return {
            (0, 0): rand_t(min_a, min_a + 3),
            (1, 0): rand_t(min_a, min_a + 4),
            (0, 1): rand_t(min_a, min_a + 4),
            (1, 1): rand_t(min_a + 1, min_a + 5),
        }

    print("=== LAB 3 (CHAR 2, M=24): HOSTILE VARIABLE-a(X, Y) TERNARY CHART-DISCOVERY SWEEP ===")
    families = ("FamV1_MovingA", "FamV2_AnisoNorm", "FamV3_CurvedB1", "FamV4_SingularB1", "FamV6_CritTrap")
    for fam in families:
        witnesses = 0
        exits = {}
        survivors = 0
        slice_hits = {}
        hard_escapes = []
        trials = 250
        for tr in range(trials):
            # Plant random integral (x, y, z) and construct b(X, Y) = Z^2 + a*Z + (planted zero at (x, y))
            # so EVERY trial starts from a GUARANTEED integral witness (x, y, z)!
            x = rng.next_int(1 << 12)
            y = rng.next_int(1 << 12)
            z = rng.next_int(1 << 12)
            a_poly = make_var_a(m // 2)  # 2*v(a) >= m so F1 (1-var NH in Z) is DEFEATED!

            if fam == "FamV1_MovingA":
                # B_1 = Y + c0 + c1*X, S = deep mixed terms + higher Y^3 perturbation
                b1_poly = {(0, 1): 1, (0, 0): rand_t(0, 4), (1, 0): rand_t(0, 4)}
                s_poly = {
                    (1, 1): rand_t(m // 2 - 2, m // 2 + 2),
                    (0, 3): rand_t(m // 2 - 1, m // 2 + 3),
                    (2, 1): rand_t(m // 2 - 1, m // 2 + 3),
                }
            elif fam == "FamV2_AnisoNorm":
                # Anisotropic quadratic norm t^g*(X^2 + XY + Y^2) + t*B_1^2 + deep linear
                b1_poly = {(0, 1): 1, (1, 0): 1, (0, 0): rand_t(1, 5)}
                g = rng.next_int(4)  # shallow anisotropic norm!
                c_aniso = 1 << g
                s_poly = {
                    (2, 0): c_aniso,
                    (1, 1): c_aniso,
                    (0, 2): c_aniso,
                    (1, 0): rand_t(m // 2, m // 2 + 4),
                    (0, 1): rand_t(m // 2, m // 2 + 4),
                }
            elif fam == "FamV3_CurvedB1":
                # Curved B_1 = Y + X^2 + t^k*X (defeats linear shears!) + Y^3/X^2*Y perturbations
                b1_poly = {(0, 1): 1, (2, 0): 1, (1, 0): rand_t(1, 4)}
                s_poly = {
                    (1, 1): rand_t(m // 2 - 1, m // 2 + 3),
                    (0, 3): rand_t(m // 2, m // 2 + 3),
                    (3, 0): rand_t(m // 2 - 1, m // 2 + 3),
                }
            elif fam == "FamV4_SingularB1":
                # Singular nodal B_1 = X*Y + t^k, with (x, y) planted near (0, 0) so grad B_1 is DEEP!
                x = rand_t(2, 6)
                y = rand_t(2, 6)
                b1_poly = {(1, 1): 1, (0, 0): rand_t(4, 9)}
                s_poly = {
                    (2, 0): rand_t(2, 6),
                    (0, 2): rand_t(2, 6),
                    (1, 1): rand_t(m // 2, m // 2 + 4),
                    (3, 0): rand_t(m // 2 - 1, m // 2 + 3),
                    (0, 3): rand_t(m // 2 - 1, m // 2 + 3),
                }
            else:  # FamV6_CritTrap
                # Planted simultaneous critical point: force dF/dX(x,y,z) == dF/dY(x,y,z) == 0 mod t^{m//2+2}
                # Take B_1 = X*Y + Y^2 + t^k, S = c_20*X^2 + c_02*Y^2 + c_30*X^3 + c_03*Y^3 + lin_x*X + lin_y*Y
                # Choose lin_x, lin_y so F_X(x,y,z) == 0 and F_Y(x,y,z) == 0 EXACTLY!
                b1_poly = {(1, 1): 1, (0, 2): 1, (0, 0): rand_t(1, 5)}
                s_poly = {
                    (2, 0): rand_t(0, 4),
                    (0, 2): rand_t(0, 4),
                    (3, 0): rand_t(m // 2 - 2, m // 2 + 2),
                    (0, 3): rand_t(m // 2 - 2, m // 2 + 2),
                    (2, 1): rand_t(m // 2 - 2, m // 2 + 2),
                    (1, 2): rand_t(m // 2 - 2, m // 2 + 2),
                }
                b_tmp = f2_poly_add(f2_poly_shift_t(f2_poly_sq(b1_poly, mask), 1, mask), s_poly, mask)
                # Adjust linear terms (1, 0) and (0, 1) to kill F_X and F_Y at (x, y, z)
                fx0 = (f2_mul(f2_poly_eval(f2_poly_deriv_x(a_poly), x, y, mask), z, mask) ^ f2_poly_eval(f2_poly_deriv_x(b_tmp), x, y, mask)) & mask
                fy0 = (f2_mul(f2_poly_eval(f2_poly_deriv_y(a_poly), x, y, mask), z, mask) ^ f2_poly_eval(f2_poly_deriv_y(b_tmp), x, y, mask)) & mask
                s_poly = f2_poly_add(s_poly, {(1, 0): fx0, (0, 1): fy0}, mask)

            # Set constant term of S so F(x, y, z) == 0 mod t^m EXACTLY!
            b_pre = f2_poly_add(f2_poly_shift_t(f2_poly_sq(b1_poly, mask), 1, mask), s_poly, mask)
            ax = f2_poly_eval(a_poly, x, y, mask)
            need_c0 = (f2_sq(z, mask) ^ f2_mul(ax, z, mask) ^ f2_poly_eval(b_pre, x, y, mask)) & mask
            b_poly = f2_poly_add(b_pre, {(0, 0): need_c0}, mask)

            witnesses += 1
            ex = check_f2_filters(a_poly, b_poly, b1_poly, x, y, z, m, mask)
            if ex is not None:
                exits[ex] = exits.get(ex, 0) + 1
            else:
                survivors += 1
                hits = test_candidate_slices_f2(a_poly, b_poly, b1_poly, x, y, z, m, mask)
                for h in hits:
                    slice_hits[h] = slice_hits.get(h, 0) + 1
                if not any(h.startswith("C1") or h.startswith("C2") or h.startswith("C5") for h in hits):
                    # Genuine hard escape! Record exact diagnostic
                    _, _, rk = f2_solve_z(ax, f2_poly_eval(b_poly, x, y, mask), m, mask)
                    vh2x = f2_val(f2_poly_eval(f2_poly_hasse2_x(b_poly), x, y, mask), m)
                    vh2y = f2_val(f2_poly_eval(f2_poly_hasse2_y(b_poly), x, y, mask), m)
                    hard_escapes.append((tr, f2_val(ax, m), vh2x, vh2y, rk, hits))
        print(f"  {fam}: witnesses={witnesses}, exits={exits}, SURVIVORS={survivors}")
        if survivors > 0:
            print(f"    survivor slice hits={slice_hits}, hard_escapes(no C1/C2/C5)={len(hard_escapes)}")
            if hard_escapes:
                print(f"    sample hard_escapes (tr, v_a, v_h2x, v_h2y, z_img_rank, diag): {hard_escapes[:4]}")


# ---------------- Exact F_3[[t]]/(t^M) for FamV5 (3-Channel Char 3) ----------------

def t3_add(a, b):
    return [(x + y) % 3 for x, y in zip(a, b)]


def t3_sub(a, b):
    return [(x - y) % 3 for x, y in zip(a, b)]


def t3_mul(a, b):
    n = len(a)
    out = [0] * n
    for i, ai in enumerate(a):
        if ai:
            for j in range(n - i):
                bj = b[j]
                if bj:
                    out[i + j] = (out[i + j] + ai * bj) % 3
    return out


def t3_cube(a):
    n = len(a)
    out = [0] * n
    for i, ai in enumerate(a):
        idx = 3 * i
        if idx >= n:
            break
        out[idx] = ai
    return out


def t3_shift(a, sh):
    n = len(a)
    if sh >= n:
        return [0] * n
    return [0] * sh + a[: n - sh]


def t3_val(a):
    for i, ai in enumerate(a):
        if ai:
            return i
    return len(a)


def run_f3_three_channel():
    """FamV5: Char-3 3-channel coupling Z^3 - a(X, Y)*Z - (t*B_1^3 + t^2*B_2^3 + S) == 0 mod t^M!
    Tests the launchpad line 284 question: when TWO positive channels (t and t^2) are active
    simultaneously, does the 3-channel separated theorem (P18(5)) fire cleanly, and what happens
    when B_1 and B_2 are ALGEBRAICALLY DEPENDENT vs INDEPENDENT (det J(B_1, B_2) = unit vs deep)?!
    """
    print("\n=== LAB 3 (CHAR 3, M=18): FamV5 3-CHANNEL COUPLING Z^3 - a(X,Y)*Z - (t*B_1^3 + t^2*B_2^3 + S) ===")
    m = 18
    rng = LCG(314159)

    def rand_t3(min_v, max_v):
        v = min_v + rng.next_int(max_v - min_v + 1)
        out = [0] * m
        if v < m:
            out[v] = 1 + rng.next_int(2)
            for k in range(v + 1, min(m, v + 5)):
                out[k] = rng.next_int(3)
        return out

    # Compare (A) Independent channels B_1 = X, B_2 = Y (det J = 1, unit!)
    # vs      (B) Dependent / collinear channels B_1 = X + Y, B_2 = X + Y + t^k*Y (det J = t^k, deep!)
    for mode in ("Indep_B1=X_B2=Y", "Dep_B1=X+Y_B2=X+Y+t^3*Y"):
        total = 0
        sep_fires = 0
        nh_z_fires = 0
        nh_xy_fires = 0
        surv_3chan = 0
        base_trunc_rescued = 0
        for _ in range(120):
            x = rand_t3(0, 3)
            y = rand_t3(0, 3)
            z = rand_t3(0, 3)
            # Variable a(X, Y) = a0 + a1*X + a2*Y with v(a) >= 12 (so 3*v(a) >= 2*18 = 36 -> 1-var NH in Z fails!)
            a0 = rand_t3(12, 14)
            a1 = rand_t3(12, 15)
            a2 = rand_t3(12, 15)
            ax = t3_add(a0, t3_add(t3_mul(a1, x), t3_mul(a2, y)))
            # Perturbation S(X, Y) = c1*X + c2*Y + c11*X*Y + c0
            # Sweep c1, c2 right around the separated cutoff: 3*v(c) > 2*M + lambda_i => v(c) > (36 + 2)/3 = 12.6 => 13!
            c1 = rand_t3(10, 15)
            c2 = rand_t3(10, 15)
            c11 = rand_t3(11, 15)
            if mode.startswith("Indep"):
                b1 = x
                b2 = y
                lam1, lam2 = 1, 2
            else:
                b1 = t3_add(x, y)
                b2 = t3_add(b1, t3_shift(y, 3))
                # In coordinates U = X + Y, V = Y: t*U^3 + t^2*(U + t^3*V)^3 = (t + t^2)*U^3 + t^{11}*V^3!
                lam1, lam2 = 1, 11
            # Plant c0 so F(x, y, z) == 0 mod t^m
            rhs_no_c0 = t3_add(
                t3_add(t3_shift(t3_cube(b1), 1), t3_shift(t3_cube(b2), 2)),
                t3_add(t3_add(t3_mul(c1, x), t3_mul(c2, y)), t3_mul(c11, t3_mul(x, y))),
            )
            lhs_z = t3_sub(t3_cube(z), t3_mul(ax, z))
            c0 = t3_sub(lhs_z, rhs_no_c0)
            total += 1
            # Check F1: 1-var NH in Z (3*v(a) < 2*m)
            if 3 * t3_val(ax) < 2 * m:
                nh_z_fires += 1
                continue
            # Check F2: 1-var NH in X or Y (holding Z fixed)
            # F_X = -a1*z - c1 - c11*y; F_Y = -a2*z - c2 - c11*x
            # Higher Hasse in X: F^{[3]}_X = -(t + t^2 or t) -> val = 1!
            # NH in X needs (3-1)*m - 3*v(F_X) + 1 > 0 => 3*v(F_X) < 2*m + 1 (since F^{[2]}_X == 0!)
            fx = t3_add(t3_mul(a1, z), t3_add(c1, t3_mul(c11, y)))
            fy = t3_add(t3_mul(a2, z), t3_add(c2, t3_mul(c11, x)))
            vfx = t3_val(fx)
            # In the dependent chart U=X+Y,V=Y, the V derivative is
            # F_Y-F_X and c11*X*Y contributes -c11*V^2 to the target.
            dependent = not mode.startswith("Indep")
            derivative_v = t3_sub(fy, fx) if dependent else fy
            v_derivative = t3_val(derivative_v)
            second_ok = not dependent or m - 2 * v_derivative + t3_val(c11) > 0
            if 3 * vfx < 2 * m + lam1 or (second_ok and 3 * v_derivative < 2 * m + lam2):
                nh_xy_fires += 1
                continue
            # This is a coefficient-depth filter. The variable z-slope
            # still needs a separated chart certificate.
            linear_v = t3_sub(c2, c1) if dependent else c2
            vc1, vc2, vc11 = t3_val(c1), t3_val(linear_v), t3_val(c11)
            if 3 * vc1 > 2 * m + lam1 and 3 * vc2 > 2 * m + lam2 and 3 * vc11 > 2 * m + max(lam1, lam2):
                sep_fires += 1
                continue
            surv_3chan += 1
            # Check if 4-digit truncation of (x, y) ALREADY lifts in Z or (X, Y) at cutoff D - 1 = max(lam1, lam2) - 3!
            # Wait: for Indep, D = 1 + max(1 - 3, 2 - 3) = 0 -> ALWAYS feasible at cutoff m!
            # Check directly if truncating (x, y) to 4 digits preserves solvability mod t^m (fixing x_b, y_b, solving for z)!
            xb = x[:4] + [0] * (m - 4)
            yb = y[:4] + [0] * (m - 4)
            # Check if z itself works or if (x_b, y_b) satisfies residual >= max(lam1, lam2) - 2
            axb = t3_add(a0, t3_add(t3_mul(a1, xb), t3_mul(a2, yb)))
            b1b = xb if mode.startswith("Indep") else t3_add(xb, yb)
            b2b = yb if mode.startswith("Indep") else t3_add(b1b, t3_shift(yb, 3))
            rhsb = t3_add(
                t3_add(t3_shift(t3_cube(b1b), 1), t3_shift(t3_cube(b2b), 2)),
                t3_add(c0, t3_add(t3_add(t3_mul(c1, xb), t3_mul(c2, yb)), t3_mul(c11, t3_mul(xb, yb)))),
            )
            # Solve Z^3 - axb*Z == rhsb mod t^m? Even better: just check if (xb, yb, z) has val >= m? No, check full F_3 linear solver for Z!
            # Quick check: in separated 3-channel, can (xb, yb, zb) solve mod t^m?
            # Use max_val_over_w_add_p-style solver for Z^3 - axb*Z == rhsb
            pivs = {}
            for j in range(m):
                zj = [0] * m
                zj[j] = 1
                vec = t3_sub(t3_cube(zj), t3_mul(axb, zj))
                while True:
                    r = t3_val(vec)
                    if r >= m:
                        break
                    if r not in pivs:
                        inv = 1 if vec[r] == 1 else 2
                        pivs[r] = [(v * inv) % 3 for v in vec]
                        break
                    pv = pivs[r]
                    fac = vec[r]
                    vec = [(vec[k] - fac * pv[k]) % 3 for k in range(m)]
            rem = list(rhsb)
            ok = True
            for r in range(m):
                if rem[r] != 0:
                    if r in pivs:
                        pv = pivs[r]
                        fac = rem[r]
                        rem = [(rem[k] - fac * pv[k]) % 3 for k in range(m)]
                    else:
                        ok = False
                        break
            if ok:
                base_trunc_rescued += 1
        print(f"  {mode}: total={total}, NH_Z={nh_z_fires}, NH_XY={nh_xy_fires}, Sep3={sep_fires}, SURV={surv_3chan} (base_4dig_ok={base_trunc_rescued})")


def main():
    run_f2_families()
    run_f3_three_channel()


if __name__ == "__main__":
    main()
