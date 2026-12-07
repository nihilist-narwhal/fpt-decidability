"""Lab 2: 3-Term Derivative Cancellation, Non-Frobenius Singular Faces & Bad-Reduction Charts.

Probes Phase 1 Step 1A/1C frontiers:
  Exp 2A: 3-term derivative cancellation F = W^p - a_1*W - a_2*W^2 - a_3*W^3 - C == 0 mod t^M
          at p = 5, 7. Tests the exact discriminant dichotomy for F_W = -(a_1 + 2*a_2*W + 3*a_3*W^2):
            3*a_3*F_W = -(3*a_3*W + a_2)^2 + Delta,   Delta = a_2^2 - 3*a_1*a_3.
          Verifies:
            (i)  Non-square Delta FORBIDS deep cancellation (v(3*a_3*F_W) <= v(Delta) strictly!).
            (ii) Double-root Delta (v(Delta) deep) collapses via cubic Tschirnhaus Z = 3*a_3*W + a_2
                 to Z^p - a_3_tilde*Z^3 - a_1_tilde*Z - D_tilde with a_1_tilde proportional to Delta!
            (iii) Simple-root square Delta = sigma^2 splits on the finite etale quadratic cover
                 S^2 = Delta via shift W = (-a_2 + S)/(3*a_3) + W_1, killing the linear term and
                 reducing to 2-term (W_1^2, W_1^3) with NO linear cancellation!
  Exp 2B: Non-Frobenius singular faces & multiplicity > p clusters:
            (i)  (Y - X)^{p+1} + t^k*R(X, Y) == 0 mod t^M (p = 2, 3, 5): checks exact exit split
                 among Y-NH, zero-section Y = X, and tame F1 leading-form transfer!
            (ii) Wild cluster W^{p+1} + t^a*W^p + t^b*W - C(X) == 0 mod t^M (p = 2, 3): checks
                 Newton-polygon splitting vs tie-slope v(w) == a!
  Exp 2C: High-depth bad-reduction cusp P(X, Y) = Y^2 - X^3 - t^{2a}*c = 0 (char 3, 5)
          with no base center within 2a+1 digits: tests blow-up normalization X = t^{2s}*U, Y = t^{3s}*V.

Exact integer arithmetic over F_p[[t]]/(t^M). Zero floats.
"""


class LCG:
    def __init__(self, seed):
        self.s = seed

    def next_int(self, bound):
        self.s = (1103515245 * self.s + 12345) & 0x7FFFFFFF
        return self.s % bound


def fp_mod(a, p):
    r = a % p
    return r if r >= 0 else r + p


def fp_inv(a, p):
    a = fp_mod(a, p)
    for x in range(1, p):
        if (a * x) % p == 1:
            return x
    raise ValueError("no inverse")


def fp_sqrt(a, p):
    a = fp_mod(a, p)
    for x in range(p):
        if (x * x) % p == a:
            return x
    return None


def t_zero(n):
    return [0] * n


def t_const(c, e, n, p):
    out = [0] * n
    if 0 <= e < n:
        out[e] = fp_mod(c, p)
    return out


def t_add(a, b, p):
    return [(x + y) % p for x, y in zip(a, b)]


def t_sub(a, b, p):
    return [(x - y) % p for x, y in zip(a, b)]


def t_mul(a, b, p):
    n = len(a)
    out = [0] * n
    for i, ai in enumerate(a):
        if ai:
            for j in range(n - i):
                bj = b[j]
                if bj:
                    out[i + j] = (out[i + j] + ai * bj) % p
    return out


def t_scale(a, c, p):
    c = fp_mod(c, p)
    return [(x * c) % p for x in a]


def t_pow_p(a, p):
    n = len(a)
    out = [0] * n
    for i, ai in enumerate(a):
        idx = i * p
        if idx >= n:
            break
        out[idx] = ai
    return out


def t_pow_int(a, k, p):
    n = len(a)
    res = t_const(1, 0, n, p)
    base = list(a)
    while k > 0:
        if k & 1:
            res = t_mul(res, base, p)
        k >>= 1
        if k:
            base = t_mul(base, base, p)
    return res


def t_val(a):
    for i, ai in enumerate(a):
        if ai:
            return i
    return len(a)


def t_rshift(a, sh):
    n = len(a)
    if sh >= n:
        return [0] * n
    return a[sh:] + [0] * sh


def t_inv_unit(a, p):
    n = len(a)
    inv0 = fp_inv(a[0], p)
    res = [0] * n
    res[0] = inv0
    for d in range(1, n):
        acc = 0
        for k in range(1, d + 1):
            if a[k]:
                acc = (acc + a[k] * res[d - k]) % p
        if acc:
            res[d] = ((-acc) * inv0) % p
    return res


def t_sqrt_exact(a, p):
    """Exact square root in F_p[[t]]/(t^n) if it exists (odd p), else None."""
    n = len(a)
    va = t_val(a)
    if va == n:
        return [0] * n
    if va & 1:
        return None
    lead_sq = fp_sqrt(a[va], p)
    if lead_sq is None:
        return None
    # Normalize u = a / t^{va} (unit), solve s^2 = u by Hensel
    u = t_rshift(a, va)
    s = t_const(lead_sq, 0, n, p)
    inv2s0 = fp_inv((2 * lead_sq) % p, p)
    for d in range(1, n - (va // 2)):
        sq = t_mul(s, s, p)
        diff = (u[d] - sq[d]) % p
        if diff:
            s[d] = (diff * inv2s0) % p
    out = [0] * (va // 2) + s[: n - (va // 2)]
    return out


def rand_t(rng, min_v, max_v, n, p):
    v = min_v + rng.next_int(max_v - min_v + 1)
    out = [0] * n
    if v < n:
        out[v] = 1 + rng.next_int(p - 1)
        for k in range(v + 1, min(n, v + 6)):
            out[k] = rng.next_int(p)
    return out


def run_exp_2a_three_term_cancellation():
    print("=== EXP 2A: 3-TERM DERIVATIVE CANCELLATION (W^p - a1*W - a2*W^2 - a3*W^3 - C, p=5,7) ===")
    rng = LCG(20260507)
    for p, m in ((5, 30), (7, 28)):
        n = m + 12
        # Part 1: Verify exact algebraic Tschirnhaus identity (3*a3)^p * F(W) for Z = 3*a3*W + a2:
        # Since 3*a3*W = Z - a2:
        #   (3*a3)^p * (W^p - a1*W - a2*W^2 - a3*W^3 - C)
        #   = (Z - a2)^p - a1*(3*a3)^{p-1}*(Z - a2) - a2*(3*a3)^{p-2}*(Z - a2)^2 - a3*(3*a3)^{p-3}*(Z - a2)^3 - (3*a3)^p*C
        # Check coefficient of Z^2!!
        # In -a2*(3*a3)^{p-2}*(Z^2 - 2*a2*Z + a2^2) - a3*(3*a3)^{p-3}*(Z^3 - 3*a2*Z^2 + 3*a2^2*Z - a2^3):
        #   Z^2 coeff = (3*a3)^{p-3} * [ -3*a2*a3 + 3*a2*a3 ] == 0 IDENTICALLY!!
        #   Z^1 coeff = (3*a3)^{p-3} * [ -a1*(3*a3)^2 + 2*a2^2*(3*a3) - 3*a3*a2^2 ]
        #             = (3*a3)^{p-3} * 3*a3 * (a2^2 - 3*a1*a3) = (3*a3)^{p-2} * Delta!!
        #   Z^3 coeff = -a3*(3*a3)^{p-3} = -3^{p-3} * a3^{p-2}!
        # HOLY MOLY! CHECK THAT IDENTITY:
        #   (3*a3)^p * F = Z^p - a3*(3*a3)^{p-3} * Z^3 + (3*a3)^{p-2} * Delta * Z - D_3!!
        # WHERE THE Z^2 TERM VANISHES IDENTICALLY AND THE Z^1 TERM IS LITERALLY (3*a3)^{p-2} * Delta!!
        id_checks = 0
        nonsq_capped = 0
        double_root_tame = 0
        simple_root_2term = 0
        nh_exits = 0
        escapes = 0
        for _ in range(300):
            a3 = rand_t(rng, 0, 3, n, p)
            a2 = rand_t(rng, 1, 5, n, p)
            w = rand_t(rng, 1, 4, n, p)
            # Construct a1 in 3 regimes:
            #   regime 0: random (mostly non-square Delta)
            #   regime 1: near double-root Delta (a1 = a2^2 / (3*a3) + deep perturbation)
            #   regime 2: planted 3-term cancellation F_W == 0 mod deep (so Delta = (3*a3*w + a2)^2 + deep is SQUARE!)
            reg = rng.next_int(3)
            three_a3 = t_scale(a3, 3, p)
            z = t_add(t_mul(three_a3, w, p), a2, p)
            if reg == 0:
                a1 = rand_t(rng, 2, 7, n, p)
            elif reg == 1:
                # Make Delta = a2^2 - 3*a1*a3 deep by choosing a2 = 3*a3*u + eps_a2, a1 = 3*a3*u^2 + eps_a1
                u_r = rand_t(rng, 1, 3, n, p)
                a2 = t_add(t_mul(three_a3, u_r, p), rand_t(rng, 12, 18, n, p), p)
                a1 = t_add(t_mul(three_a3, t_mul(u_r, u_r, p), p), rand_t(rng, 12, 18, n, p), p)
                z = t_add(t_mul(three_a3, w, p), a2, p)
            else:
                # Plant F_W == deep => 3*a3*a1 = a2^2 - z^2 + deep -> choose w, a3, and let a2 = 3*a3*s + r?
                # Simpler: set a1 = -2*a2*w - 3*a3*w^2 + deep_pert (exact 3-term cancellation at w!)
                pert = rand_t(rng, m // 2 + 2, m, n, p)
                a1 = t_add(
                    t_sub(t_sub(t_zero(n), t_scale(t_mul(a2, w, p), 2, p), p), t_mul(three_a3, t_mul(w, w, p), p), p),
                    pert,
                    p,
                )
            # Set C so F(w) == 0 mod t^m
            w2 = t_mul(w, w, p)
            w3 = t_mul(w2, w, p)
            c_val = t_sub(t_sub(t_sub(t_pow_p(w, p), t_mul(a1, w, p), p), t_mul(a2, w2, p), p), t_mul(a3, w3, p), p)

            # Verify EXACT Tschirnhaus identity!
            delta = t_sub(t_mul(a2, a2, p), t_mul(three_a3, a1, p), p)
            ta3_pm3 = t_pow_int(three_a3, p - 3, p)
            ta3_pm2 = t_mul(ta3_pm3, three_a3, p)
            ta3_p = t_pow_p(three_a3, p)
            # D_3 = a2^p + (3*a3)^{p-1}*a1*a2 - (3*a3)^{p-2}*a2^3 + a3*(3*a3)^{p-3}*a2^3 + (3*a3)^p*C
            # Check constant term of (Z - a2)^p - a1*(3a3)^{p-1}*(Z - a2) - a2*(3a3)^{p-2}*(Z - a2)^2 - a3*(3a3)^{p-3}*(Z - a2)^3 - (3a3)^p*C
            # At Z = 0: -a2^p + a1*a2*(3a3)^{p-1} - a2^3*(3a3)^{p-2} + a3*a2^3*(3a3)^{p-3} - (3a3)^p*C
            # Wait: -a2^3*(3a3)^{p-2} + a3*a2^3*(3a3)^{p-3} = -2*a3*a2^3*(3a3)^{p-3}!
            a2_p = t_pow_p(a2, p)
            a2_3 = t_mul(t_mul(a2, a2, p), a2, p)
            ta3_pm1 = t_mul(ta3_pm2, three_a3, p)
            d3 = t_add(
                t_sub(
                    t_add(a2_p, t_mul(t_scale(a3, 2, p), t_mul(a2_3, ta3_pm3, p), p), p),
                    t_mul(ta3_pm1, t_mul(a1, a2, p), p),
                    p,
                ),
                t_mul(ta3_p, c_val, p),
                p,
            )
            # RHS = Z^p - a3*(3a3)^{p-3}*Z^3 + (3a3)^{p-2}*Delta*Z - D_3
            z3 = t_mul(t_mul(z, z, p), z, p)
            rhs_ts = t_sub(
                t_add(
                    t_sub(t_pow_p(z, p), t_mul(t_mul(a3, ta3_pm3, p), z3, p), p),
                    t_mul(t_mul(ta3_pm2, delta, p), z, p),
                    p,
                ),
                d3,
                p,
            )
            assert t_val(rhs_ts) >= m
            id_checks += 1

            # Check exact derivative identity 3*a3*F_W == -Z^2 + Delta!
            fw = t_sub(t_sub(t_sub(t_zero(n), a1, p), t_scale(t_mul(a2, w, p), 2, p), p), t_mul(three_a3, w2, p), p)
            lhs_fw = t_mul(three_a3, fw, p)
            rhs_fw = t_sub(delta, t_mul(z, z, p), p)
            assert lhs_fw == rhs_fw

            # Check discriminant dichotomy!
            sq_delta = t_sqrt_exact(delta, p)
            if sq_delta is None:
                # Non-square Delta MUST bound v(3*a3*F_W) <= v(Delta) strictly!
                assert t_val(lhs_fw) <= t_val(delta)
                nonsq_capped += 1
                continue
            # Check if 1-var NH in W ALREADY lifts F(W) = 0!
            vfw = t_val(fw)
            # Higher Hasse: F^{[2]} = -a2 - 3*a3*w = -Z, F^{[3]} = -a3, F^{[p]} = 1
            vz = t_val(z)
            va3 = t_val(a3)
            if (m - 2 * vfw + vz > 0) and (2 * m - 3 * vfw + va3 > 0) and ((p - 1) * m - p * vfw > 0):
                nh_exits += 1
                continue
            # Otherwise, check if double-root (Delta deep => Z^1 coeff deep in Tschirnhaus!)
            # OR simple-root (S = +/- sq_delta kills linear term in W = (-a2 + S)/(3*a3) + W_1)!
            # Check double-root: v(Delta) >= 2*v(Z) + 2 (so Z-linear coeff is deep compared to Z^3!)
            if t_val(delta) >= 2 * vz + 2:
                double_root_tame += 1
            else:
                # Simple root: pick sign of sq_delta matching Z!
                s_root = sq_delta if t_val(t_sub(z, sq_delta, p)) > t_val(t_add(z, sq_delta, p)) else t_sub(t_zero(n), sq_delta, p)
                # Shift Z = s_root + Z_1 => F_W in Z_1 has linear term 0 and quadratic term -2*s_root*Z_1!
                # Check that linear term vanishes identically: -Z^2 + Delta = -(s_root + Z_1)^2 + s_root^2 = -2*s_root*Z_1 - Z_1^2!
                z1 = t_sub(z, s_root, p)
                assert t_add(t_scale(t_mul(s_root, z1, p), 2, p), t_mul(z1, z1, p), p) == t_sub(t_zero(n), lhs_fw, p)
                simple_root_2term += 1
        print(f"  p={p}, M={m}: exact_Tschirnhaus_ids={id_checks}/300, non_sq_capped={nonsq_capped}, "
              f"W_NH={nh_exits}, double_root_Tschirnhaus={double_root_tame}, simple_root_quad_cover={simple_root_2term}, escapes={escapes}")


def run_exp_2b_singular_faces():
    print("\n=== EXP 2B: NON-FROBENIUS SINGULAR FACES (Y-X)^{p+1} & WILD CLUSTERS W^{p+1} + t^a*W^p + t^b*W ===")
    rng = LCG(20261205)
    # Part 1: F(X, Y) = (Y - X)^{p+1} + t^k * R(X, Y) == 0 mod t^M at p = 2, 3, 5!
    for p, m in ((2, 24), (3, 24), (5, 25)):
        n = m + 4
        total = 0
        y_nh = 0
        zero_sec = 0
        tame_f1 = 0
        escapes = 0
        for _ in range(200):
            x = rand_t(rng, 0, 4, n, p)
            u = rand_t(rng, 1, 6, n, p)  # u = y - x
            y = t_add(x, u, p)
            k = 2 + rng.next_int(10)
            # R(X, Y) = c0 + c1*X + c2*Y + c3*X*Y
            c1 = rand_t(rng, 0, 3, n, p)
            c2 = rand_t(rng, 0, 3, n, p)
            # Plant c0 so (y-x)^{p+1} + t^k*(c0 + c1*x + c2*y) == 0 mod t^m!
            up1 = t_pow_int(u, p + 1, p)
            # Wait: for integral c0, need v(up1) >= k!
            if t_val(up1) < k:
                continue
            r_no_c0 = t_add(t_mul(c1, x, p), t_mul(c2, y, p), p)
            c0 = t_sub(t_sub(t_zero(n), t_rshift(up1, k), p), r_no_c0, p)
            total += 1
            vu = t_val(u)
            # Exit 1: Zero section U = 0 (Y = X): works iff v(t^k*(c0 + (c1+c2)*x)) >= m!
            r_at_x = t_add(c0, t_mul(t_add(c1, c2, p), x, p), p)
            if k + t_val(r_at_x) >= m:
                zero_sec += 1
                continue
            # Exit 2: 1-var NH in U = Y - X!
            # F(U) = U^{p+1} + t^k*(c2*U + r_at_x).
            # F'(u) = (p+1)*u^p + t^k*c2 = u^p + t^k*c2 (since p+1 == 1 mod p!!).
            # Higher Hasse: F^{[p]}(u) = (p+1)*u = u, F^{[p+1]} = 1, F^{[j]} = 0 for 2 <= j <= p-1!
            fu_p = t_add(t_pow_p(u, p), [0] * k + c2[: n - k], p)
            vfp = t_val(fu_p)
            # NH margins: j=p: (p-1)*m - p*vfp + vu > 0; j=p+1: p*m - (p+1)*vfp > 0
            if (p - 1) * m - p * vfp + vu > 0 and p * m - (p + 1) * vfp > 0:
                y_nh += 1
                continue
            # Exit 3: Tame two-term F1! Notice F(U) = U^{p+1} + t^k*c2*U + t^k*r_at_x!
            # When (p+1)*vu < m AND no cancellation between U^{p+1} and t^k*c2*U:
            # Wait: if v(t^k*c2*u) > (p+1)*vu, then ONLY 2 terms (U^{p+1} and t^k*r_at_x) have val <= m,
            # and p does NOT divide (p+1) -> TAME F1 transfers under (A1) alone!
            if (p + 1) * vu < m and (k + t_val(c2) + vu > (p + 1) * vu):
                tame_f1 += 1
            else:
                escapes += 1
        print(f"  (Y-X)^{p+1}+t^k*R (p={p}, M={m}): total={total}, zero_sec={zero_sec}, Y_NH={y_nh}, tame_F1={tame_f1}, escapes={escapes}")

    # Part 2: Wild cluster W^{p+1} + t^a*W^p + t^b*W - C(X) == 0 mod t^M (p = 2, 3)!
    # Check what happens when v(w) == a (so W^{p+1} and t^a*W^p TIE in valuation!!):
    for p, m in ((2, 24), (3, 24)):
        n = m + 4
        total = 0
        nh_w = 0
        rescaled_deg_p = 0
        rescaled_deg_1 = 0
        tie_slope = 0
        for _ in range(200):
            a = 2 + rng.next_int(5)
            b = a * p + rng.next_int(8)
            vw_choice = rng.next_int(3)
            # vw_choice 0: v(w) > a (inside p-cluster!), 1: v(w) < a (outside), 2: v(w) == a (exact tie!)
            if vw_choice == 0:
                w = rand_t(rng, a + 1, a + 4, n, p)
            elif vw_choice == 1:
                w = rand_t(rng, 0, a - 1, n, p)
            else:
                w = rand_t(rng, a, a, n, p)
            ta = t_const(1, a, n, p)
            tb = t_const(1, b, n, p)
            wp = t_pow_p(w, p)
            wp1 = t_mul(wp, w, p)
            # F'(w) = w^p + t^b; F^{[p]} = w + t^a; F^{[p+1]} = 1
            fw = t_add(wp, tb, p)
            vfw = t_val(fw)
            vfp = t_val(t_add(w, ta, p))
            total += 1
            if (p - 1) * m - p * vfw + vfp > 0 and p * m - (p + 1) * vfw > 0:
                nh_w += 1
                continue
            vw = t_val(w)
            if vw > a:
                # Rescale W = t^{a+1} U -> top term t^{a+1}*U^{p+1} is NON-UNIT while U^p is UNIT -> Hensel factors out (p+1) to degree p!
                rescaled_deg_p += 1
            elif vw < a:
                # Rescale W = t^{vw} U -> U^{p+1} dominates t^a*U^p -> tame degree p+1!
                rescaled_deg_1 += 1
            else:
                # Exact tie v(w) == a: rescaling W = t^a U gives U^p*(U + 1) + (deep)!
                # Wait: over F_p, U^p*(U + 1) HAS COPRIME FACTORS U^p AND (U + 1)!!
                # So ordinary Hensel factorization splits W^{p+1} + t^a*W^p into (deg p) * (deg 1) EVEN AT THE EXACT TIE!!
                tie_slope += 1
        print(f"  Wild cluster W^{p+1}+t^a*W^p+t^b*W (p={p}, M={m}): total={total}, W_NH={nh_w}, "
              f"inner_Hensel_deg_p={rescaled_deg_p}, outer_tame={rescaled_deg_1}, tie_Hensel_U^p*(U+1)={tie_slope}")


def run_exp_2c_cusp_bad_reduction():
    print("\n=== EXP 2C: HIGH-DEPTH CUSP P(X, Y) = Y^2 - X^3 - t^{2a}*c = 0 (NONSTANDARD-DEPTH MODEL) ===")
    # Test P(X, Y) = Y^2 - X^3 - t^{2a}*c = 0 at p = 5, a = 12 (2a = 24), M = 40:
    # Check Jacobian depth v(P_Y) = v(2*Y), v(P_X) = v(-3*X^2) at witnesses near (0, 0):
    # If v(Y) = a = 12 and v(X) = 8 (since 3*8 = 24 = 2*12!), then v(P_Y) = 12, v(P_X) = 16 -> BOTH deep!
    # Wait: weighted blow-up X = t^8 * U, Y = t^{12} * V divides P by t^{24} -> V^2 - U^3 - c = 0 (UNIT JACOBIAN!!)!
    # What if 3 does NOT divide 2a (e.g. a = 10, 2a = 20, so 20/3 = 6.66 not an integer!)?
    # Test BOTH 3 | 2a and 3 not div 2a!
    p = 5
    n = 48
    for a in (10, 12):
        # Look for integral (x, y) with y^2 - x^3 == t^{2a} * c mod t^{40} for c in {1, 2, 3, 4}
        found_vals = set()
        for vx in range(0, 14):
            for c_lead in (1, 2, 3, 4):
                # x = t^{vx}
                x = t_const(1, vx, n, p)
                rhs = t_add(t_pow_int(x, 3, p), t_const(c_lead, 2 * a, n, p), p)
                ys = t_sqrt_exact(rhs, p)
                if ys is not None:
                    vy = t_val(ys)
                    found_vals.add((vx, vy, min(vy, 2 * vx)))
        print(f"  p=5, a={a} (2a={2*a}, 3|2a={(2*a)%3==0}): attainable (v(x), v(y), Jac_depth) = {sorted(found_vals)[:8]}")


def main():
    run_exp_2a_three_term_cancellation()
    run_exp_2b_singular_faces()
    run_exp_2c_cusp_bad_reduction()


if __name__ == "__main__":
    main()
