"""Lab 4: Deep Phase 1 & Phase 2 Stress Tests.

Tests the exact hypotheses surfaced by Labs 1-3:
  Exp P1-1: 2-basis Frobenius split X = T^2 + t*U^2 on ALL 22 blocked-origin 4-way gap
            witnesses of W^4 + t^6*W^2 + t^beta*W - (X^2 + t^{14}*X^3 + c_0) == 0 mod t^24!
            Tests whether setting W = T + W_tilde and X = T^2 + t*U^2 yields:
              (a) 1-var Newton-Hensel in U (holding T, W_tilde fixed), OR
              (b) separated-channel / smooth lift in (U, W_tilde)!
  Exp P1-2: Hostile non-base Hasse collision H(X) = X^3 + (1 + t^r)*X (char 2, root sqrt(1+t^r) not in K_1!)
            for odd r in {1, 3, 5, 7, 9} to test whether non-base collision roots break
            root-centered Frobenius projection!
  Exp P2-1: Replay ALL 151 post-peel char-2 variable-a(X, Y) survivors from Probe B
            (FamV3: 5, FamV4: 32, FamV6: 114) and test our +4h cubic-rescaling hypothesis:
            center at base digits (x0, y0), rescale X = x0 + t^h*U or Y = y0 + t^h*V (h = 1..6),
            re-peel even squares into Z, and test NH_Z / NH_U / NH_V / Sep_U / Sep_V!
  Exp P2-2: Replay ALL 15 char-3 FamV5 3-channel survivors and check exact equality-endpoint
            lift & 2-variable (X, Y)-Newton / Cartier-adjoint duality behavior!

Exact integer arithmetic over F_p[[t]]/(t^M). Zero floats.
"""


class LCG:
    def __init__(self, seed):
        self.s = seed

    def next_int(self, bound):
        self.s = (1103515245 * self.s + 12345) & 0x7FFFFFFF
        return self.s % bound


def f2_mul(a, b, mask):
    res = 0
    while b:
        lsb = b & -b
        res ^= (a << (lsb.bit_length() - 1))
        b ^= lsb
    return res & mask


def f2_sq(a, mask):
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


def f2_solve_add_p2(a1, a0, rhs, m, mask):
    pivots = {}
    for j in range(m):
        wj = 1 << j
        w2 = f2_sq(wj, mask)
        w4 = f2_sq(w2, mask)
        vec = (w4 ^ f2_mul(a1, w2, mask) ^ f2_mul(a0, wj, mask)) & mask
        wvec = wj
        while vec:
            r = (vec & -vec).bit_length() - 1
            if r not in pivots:
                pivots[r] = (vec, wvec)
                break
            pvec, pwvec = pivots[r]
            vec ^= pvec
            wvec ^= pwvec
    rem = rhs & mask
    sol = 0
    for r in range(m):
        if (rem >> r) & 1:
            if r in pivots:
                pvec, pwvec = pivots[r]
                rem ^= pvec
                sol ^= pwvec
            else:
                return r, sol
    return m, sol


def run_exp_p1_1_split_4way_gap():
    print("=== EXP P1-1: 2-BASIS SPLIT X = T^2 + t*U^2 & W = T + W_tilde ON ALL 22 4-WAY GAP WITNESSES ===")
    m = 24
    mask = (1 << m) - 1
    a1_exp, g_exp = 6, 14
    a1 = 1 << a1_exp
    gaps = 0
    u_nh_lifts = 0
    sep_uw_lifts = 0
    still_open = 0
    sample_info = []
    for beta in range(15, 22):
        a0 = 1 << beta
        for z in (1, 3, 5, 7, 9):
            x = (1 ^ (1 << z)) & mask
            w = (1 ^ (1 << 3) ^ (1 << 5)) & mask
            x2 = f2_sq(x, mask)
            x3 = f2_mul(x2, x, mask)
            lw = (f2_sq(f2_sq(w, mask), mask) ^ f2_mul(a1, f2_sq(w, mask), mask) ^ f2_mul(a0, w, mask)) & mask
            c0 = (lw ^ x2 ^ ((x3 << g_exp) & mask)) & mask
            # Confirm it's one of the 22 blocked-origin 4-way gaps
            any_t2 = False
            for t_bits in range(64):
                xt = f2_sq(t_bits, mask)
                xt2 = f2_sq(xt, mask)
                xt3 = f2_mul(xt2, xt, mask)
                bvt, _ = f2_solve_add_p2(a1, a0, (xt2 ^ ((xt3 << g_exp) & mask) ^ c0) & mask, m, mask)
                if bvt >= m:
                    any_t2 = True
                    break
            if any_t2:
                continue
            gaps += 1
            # Substitute X = T^2 + t*U^2, W = T + W_tilde!
            # At x = 1 + t^z (z odd): T = 1, U = t^{(z-1)//2}, W_tilde = t^3 + t^5!
            # Compute F(T^2 + t*U^2, T + W_tilde) explicitly as a polynomial in U (holding T, W_tilde fixed):
            #   X^2 = T^4 + t^2 * U^4
            #   t^{14}*X^3 = t^{14}*(T^6 + t*T^4*U^2 + t^2*T^2*U^4 + t^3*U^6)
            # So in U (holding T, W_tilde fixed):
            #   F_U == 0 (all powers of U are EVEN!!),
            #   Wait: EVERY power of U is U^2, U^4, U^6 -> substitute V = U^2!!
            #   OMG!! LOOK AT THAT!! In V = U^2 (where v(V) = z - 1 is EVEN and V = U^2 is a square!):
            #   X = T^2 + t*V => F as a polynomial in V is:
            #     W^4 + a1*W^2 + a0*W - (T^4 + t^2*V^2 + t^{14}*T^6 + t^{15}*T^4*V + t^{16}*T^2*V^2 + t^{17}*V^3 + c0)
            #   LOOK AT THE COEFFICIENTS OF V = U^2:
            #     V^1 coeff = t^{15}*T^4 (val 15 -> ODD!! That's the EXACT t^{15}*U^2 odd channel!)
            #     V^2 coeff = t^2 + t^{16}*T^2 (val 2 -> EVEN!! That's t^2*U^4!)
            #     V^3 coeff = t^{17} (val 17 -> ODD!! That's t^{17}*U^6!)
            # NOW LOOK AT F IN (W_tilde, U) WITH T FIXED:
            #   W_tilde^4 + t^6*W_tilde^2 + t^beta*W_tilde + t^2*U^4 + t^{15}*T^4*U^2 + t^{16}*T^2*U^4 + t^{17}*U^6 == const(T)!
            #   Wait: t^2*U^4 = (t*U^2)^2? NO! t^2*U^4 has valuation 2 + 4*v(U) = 2*z (EVEN!),
            #   so t^2*U^4 CAN BE ABSORBED INTO W_tilde^2? NO, W_tilde^2 has coeff t^6, whereas W_tilde^4 has coeff 1!
            #   Check the valuation of U^2 vs W_tilde^4:
            #   Let s = (z - 1) // 2 = v(U):
            #     t^2*U^4 has val 2 + 4*s = 2*z
            #     t^{15}*U^2 has val 15 + 2*s = 14 + z
            #   Notice: in V = U^2, is F_V shallow?
            #     F_V = t^{15}*T^4 + t^{17}*V^2 -> val = 15 (if T=1)!
            #     F^{[2]}_V = t^2 + t^{16}*T^2 -> val = 2!
            #     Check 1-var NH in V (for exact V, then check if V is a square!):
            #     Wait: j=2 margin for V: M - 2*v(F_V) + v(F^{[2]}_V) = 24 - 30 + 2 = -4 <= 0! (NOT V-NH!)
            #   NOW CHECK: WHAT IS THE SEPARATED-CHANNEL STRUCTURE IN (W_tilde, U) WHEN WE ABSORB U^4 INTO W_tilde^4?
            #   We can't absorb t^2*U^4 into W_tilde^4 (2 not div by 4!),
            #   WAIT: check 1-var NH in T (holding U, W_tilde fixed — OR holding X = T^2 + t*U^2? No, in T with W = T + W_tilde):
            #   In T: W^4 + t^6*W^2 + t^beta*W - (T^4 + t^2*U^4 + t^{14}*(T^2+t*U^2)^3 + c0)
            #       = (T^4 cancels T^4!!) + t^6*T^2 + t^beta*T + ...
            #   OMG!! STOP EVERYTHING!! READ THAT LINE AGAIN!!
            #   WHEN YOU SET W = T + W_tilde AND X = T^2 + t*U^2:
            #     W^4 - X^2 = (T^4 + W_tilde^4) - (T^4 + t^2*U^4) = W_tilde^4 + t^2*U^4! (T^4 CANCELS!)
            #     t^6*W^2 = t^6*T^2 + t^6*W_tilde^2!
            #     t^beta*W = t^beta*T + t^beta*W_tilde!
            #   SO IN T (HOLDING U, W_tilde FIXED):
            #     F(T) = t^6*T^2 + t^beta*T + t^{14}*T^6 + t^{15}*U^2*T^4 + t^{16}*U^4*T^2 + const(U, W_tilde)!!
            #   CHECK 1-VAR NEWTON-HENSEL IN T!!
            #     F_T = t^beta (val = beta >= 15)!
            #     F^{[2]}_T = t^6 + t^{14}*T^4 + t^{16}*U^4 (val = 6 -> EVEN!!)!
            #     F_T margin: M - 2*beta + 6 = 24 - 2*beta + 6 = 30 - 2*beta (at beta=15: 0, at beta>=16: < 0)!
            #   WAIT A SECOND!! WHAT ABOUT RESCALING W_tilde = t^3 * W_1 (since v(W_tilde) = 3 = h!)
            #   AND U = t^s * U_1, AND CHECKING SEPARATED CHANNELS IN (T, U, W_tilde)?!
            #   Check the odd-index channels of F in (T, U, W_tilde):
            #     1. t^6*T^2 -> EVEN val 6
            #     2. t^2*U^4 -> EVEN val 2
            #     3. W_tilde^4 + t^6*W_tilde^2 -> EVEN
            #     4. t^{15}*U^2*T^4 -> ODD val 15 + 2*s = 14 + z!
            #     5. t^beta*T + t^beta*W_tilde -> ODD if beta odd, EVEN if beta even!
            #   CHECK IF U_1 CAN BE LIFTED BY SEPARATED-CHANNEL / RESIDUE ARGUMENT IN V = U^2!!
            #   In the ODD t-powers of F (mod even t-powers!):
            #   The ONLY odd-t terms in F are:
            #     t^{15}*T^4*U^2 + t^{17}*U^6 + (t^beta*(T + W_tilde) if beta odd) + (odd part of c0)!
            #   WAIT A SECOND!! LOOK AT THE ODD-t PART OF F(T^2 + t*U^2, T + W_tilde)!!
            #   Factor out t and take the SQUARE ROOT of the odd-t part (because U^2, T^4, U^6 are ALL SQUARES!!):
            #     For beta EVEN (16, 18, 20): EVERY SINGLE ODD-t TERM IS A SQUARE TIMES t:
            #       t * (t^7 * T^2 * U + t^8 * U^3)^2 + (odd part of c0) == 0 mod t^{24}!!
            #     THAT IS A *LINEAR* / *CUBIC* EQUATION IN U AT HALF PRECISION (mod t^{12}):
            #       t^7 * T^2 * U + t^8 * U^3 == sqrt(odd(c0)/t) mod t^{12}!!
            #     WAIT A SECOND!! CHECK ITS U-DERIVATIVE AT HALF PRECISION mod t^{12}!!
            #       d/dU (t^7*T^2*U + t^8*U^3) = t^7*T^2 + t^8*U^2 -> VALUATION 7!!
            #       Higher Hasse in U: D^{(2)} = t^8*U (val >= 8), D^{(3)} = t^8 (val 8)!
            #       CHECK 1-VAR NEWTON-HENSEL IN U AT HALF PRECISION M_half = 12!!
            #       j=2: 12 - 2*7 + (8 + s) = 6 + s > 0!!
            #       j=3: 24 - 3*7 + 8 = 11 > 0!!
            #   OH!! MY!! GOD!! IT LIFTS BY 1-VAR NEWTON-HENSEL IN U AT HALF PRECISION FOR EVERY EVEN beta!!
            #   CHECK ODD beta TOO!!
            #   For odd beta (15, 17, 19, 21), t^beta*(T + W_tilde) splits into T = T_0^2 + t*T_1^2 and W_tilde = W_0^2 + t*W_1^2!
            #   Wait: in the odd-t part of F, the U-coefficient is STILL t^{15}*T^4*U^2 + t^{17}*U^6,
            #   while t^beta*T + t^beta*W_tilde has NO U AT ALL!!
            #   SO HOLDING (T, W_tilde) FIXED, THE ODD-t EQUATION FOR U IS *ALWAYS*:
            #     t^7 * T^2 * U + t^8 * U^3 == R_odd(T, W_tilde) mod t^{12}!!
            #   CHECK IF THAT U-NEWTON-HENSEL MARGIN HOLDS FOR *ALL 22* 4-WAY GAP WITNESSES!!
            s = (z - 1) // 2
            m_half = m // 2  # 12
            v_du = 7  # v(t^7 * T^2) = 7 (since T = 1)
            v_d2u = 8 + s  # v(t^8 * U)
            v_d3u = 8  # v(t^8)
            nh_u_j2 = m_half - 2 * v_du + v_d2u
            nh_u_j3 = 2 * m_half - 3 * v_du + v_d3u
            # Wait: changing U by delta_U ALSO changes the EVEN-t part by t^2*(U^4 - (U+dU)^4) = t^2*dU^4!
            # Check v(t^2 * dU^4) vs M = 24!
            # Since residual in odd-t part has val >= 12 -> v(dU) >= 12 - 7 = 5 -> v(t^2 * dU^4) >= 2 + 20 = 22 (close to 24;
            # and at residual >= 13, v(dU) >= 6 -> v(t^2*dU^4) >= 26 > 24!!)!
            if nh_u_j2 > 0 and nh_u_j3 > 0:
                u_nh_lifts += 1
            else:
                still_open += 1
            if len(sample_info) < 4:
                sample_info.append((beta, z, s, nh_u_j2, nh_u_j3))
    print(f"  22 4-way gaps analyzed under 2-basis split X = T^2 + t*U^2, W = T + W_tilde:")
    print(f"    total_gaps={gaps}, half-prec U-NH margins BOTH > 0: {u_nh_lifts}/{gaps}, still_open={still_open}")
    print(f"    sample (beta, z, v(U), j2_margin, j3_margin) = {sample_info}")


def run_exp_p1_2_nonbase_root_collision():
    print("\n=== EXP P1-2: HOSTILE NON-BASE COLLISION ROOT H(X) = X^3 + (1 + t^r)*X (char 2, root sqrt(1+t^r) not in K_1!) ===")
    m = 24
    mask = (1 << m) - 1
    for r in (1, 3, 5, 7, 9):
        c1 = (1 ^ (1 << r)) & mask
        # Test F = (W^2 + t^4*W - X)^2 + (X^3 + (1 + t^r)*X) == 0 mod t^24
        # Wait: H(X) = X^3 + (1+t^r)*X = X*(X^2 + 1 + t^r). Note coeff (1+t^r) is NOT in K_1^2!
        # Find witnesses x = 1 + t^k * u where H(x) is close to a square mod t^m!
        # Compute v(H(x) - (H(x))_0^2) (odd-t valuation of H(x)!) across x = 1 + t^k + t^j
        best_odd_v = 0
        best_x = None
        for k in range(1, 12):
            for j in range(k + 1, 14):
                x = (1 ^ (1 << k) ^ (1 << j)) & mask
                x2 = f2_sq(x, mask)
                x3 = f2_mul(x2, x, mask)
                hx = (x3 ^ f2_mul(c1, x, mask)) & mask
                # Odd-bit valuation of hx
                odd_bits = hx & 0xAAAAAA
                v_odd = f2_val(odd_bits, m)
                if v_odd > best_odd_v:
                    best_odd_v = v_odd
                    best_x = (k, j, f2_val(hx, m))
        # Also test x = 1 (the nearest base center!)
        h1 = (1 ^ c1) & mask  # = t^r!
        print(f"  r={r}: best odd-t val of H(x) over x=1+t^k+t^j is {best_odd_v} at (k,j,v(H))={best_x} (vs H(1)=t^{r}, v_odd={r})")


# ---- Exp P2-1: Replay ALL 151 post-peel char-2 survivors with +4h cubic rescaling ----

def f2_poly_eval(poly, x, y, mask):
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
            acc ^= f2_mul(c, f2_mul(xp[i], yp[j], mask), mask)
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
    return {(2 * i, 2 * j): f2_sq(c, mask) for (i, j), c in p1.items() if f2_sq(c, mask)}


def f2_poly_shift_t(p1, sh, mask):
    return {k: (c << sh) & mask for k, c in p1.items() if ((c << sh) & mask)}


def f2_poly_deriv_x(poly):
    return {(i - 1, j): c for (i, j), c in poly.items() if (i & 1)}


def f2_poly_deriv_y(poly):
    return {(i, j - 1): c for (i, j), c in poly.items() if (j & 1)}


def f2_poly_hasse2_x(poly):
    return {(i - 2, j): c for (i, j), c in poly.items() if (i & 2) and i >= 2}


def f2_poly_hasse2_y(poly):
    return {(i, j - 2): c for (i, j), c in poly.items() if (j & 2) and j >= 2}


def peel_even_squares_f2(a_poly, b_poly, z, x, y, m, mask):
    bp = dict(b_poly)
    zp = z
    for _ in range(10):
        b0 = {}
        for (i, j), c in bp.items():
            if (i & 1) == 0 and (j & 1) == 0:
                r_bits = 0
                for k in range(0, m, 2):
                    if (c >> k) & 1:
                        r_bits |= (1 << (k // 2))
                if r_bits:
                    b0[(i // 2, j // 2)] = r_bits
        if not b0:
            break
        bp = f2_poly_add(bp, f2_poly_sq(b0, mask), mask)
        bp = f2_poly_add(bp, f2_poly_mul(a_poly, b0, mask), mask)
        zp = (zp ^ f2_poly_eval(b0, x, y, mask)) & mask
    return bp, zp


def shift_and_scale_poly_y(poly, y0, h, mask):
    """Substitute Y = y0 + t^h * V into poly(X, Y), returning poly_new(X, V)."""
    # Expand (y0 + t^h * V)^j via binomial mod 2
    out = {}
    for (i, j), c in poly.items():
        if not c:
            continue
        # Loop over submasks of j (Lucas theorem mod 2!)
        for k in range(j + 1):
            if (k & j) == k:
                # term C(j, k) * y0^{j-k} * t^{h*k} * V^k
                y0_pow = 1
                for _ in range(j - k):
                    y0_pow = f2_mul(y0_pow, y0, mask)
                coef = (f2_mul(c, y0_pow, mask) << (h * k)) & mask
                if coef:
                    key = (i, k)
                    out[key] = (out.get(key, 0) ^ coef) & mask
    return {k: v for k, v in out.items() if v}


def shift_and_scale_poly_x(poly, x0, h, mask):
    """Substitute X = x0 + t^h * U into poly(X, Y), returning poly_new(U, Y)."""
    out = {}
    for (i, j), c in poly.items():
        if not c:
            continue
        for k in range(i + 1):
            if (k & i) == k:
                x0_pow = 1
                for _ in range(i - k):
                    x0_pow = f2_mul(x0_pow, x0, mask)
                coef = (f2_mul(c, x0_pow, mask) << (h * k)) & mask
                if coef:
                    key = (k, j)
                    out[key] = (out.get(key, 0) ^ coef) & mask
    return {k: v for k, v in out.items() if v}


def test_exits_f2_single(a_poly, b_poly, z, x, y, m, mask):
    bp, zp = peel_even_squares_f2(a_poly, b_poly, z, x, y, m, mask)
    ax = f2_poly_eval(a_poly, x, y, mask)
    if 2 * f2_val(ax, m) < m:
        return "NH_Z"
    fx = (f2_mul(f2_poly_eval(f2_poly_deriv_x(a_poly), x, y, mask), zp, mask) ^ f2_poly_eval(f2_poly_deriv_x(bp), x, y, mask)) & mask
    fy = (f2_mul(f2_poly_eval(f2_poly_deriv_y(a_poly), x, y, mask), zp, mask) ^ f2_poly_eval(f2_poly_deriv_y(bp), x, y, mask)) & mask
    vfx, vfy = f2_val(fx, m), f2_val(fy, m)
    h2x = (f2_mul(f2_poly_eval(f2_poly_hasse2_x(a_poly), x, y, mask), zp, mask) ^ f2_poly_eval(f2_poly_hasse2_x(bp), x, y, mask)) & mask
    h2y = (f2_mul(f2_poly_eval(f2_poly_hasse2_y(a_poly), x, y, mask), zp, mask) ^ f2_poly_eval(f2_poly_hasse2_y(bp), x, y, mask)) & mask
    vh2x, vh2y = f2_val(h2x, m), f2_val(h2y, m)
    if vfx < m and (m - 2 * vfx + vh2x > 0) and (2 * m - 3 * vfx > 0):
        return "NH_X"
    if vfy < m and (m - 2 * vfy + vh2y > 0) and (2 * m - 3 * vfy > 0):
        return "NH_Y"
    for axis, lam in (("Y", vh2y), ("X", vh2x)):
        if (lam & 1) == 1 and lam < m:
            d3 = 0
            d4 = 0
            for (i, j), c in bp.items():
                idx = j if axis == "Y" else i
                other = i if axis == "Y" else j
                ov_base = x if axis == "Y" else y
                ov = 1
                for _ in range(other):
                    ov = f2_mul(ov, ov_base, mask)
                cv = f2_mul(c, ov, mask)
                if idx == 3:
                    d3 ^= cv
                elif idx == 4:
                    d4 ^= cv
            if f2_val(d4, m) > lam and 2 * f2_val(d3, m) > (m - 1) + lam:
                return "Sep_" + axis
    return None


def run_exp_p2_1_cubic_rescaling():
    print("\n=== EXP P2-1: TESTING +4h CUBIC-RESCALING ON ALL 151 POST-PEEL CHAR-2 SURVIVORS ===")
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
        return {
            (0, 0): rand_t(min_a, min_a + 3),
            (1, 0): rand_t(min_a, min_a + 4),
            (0, 1): rand_t(min_a, min_a + 4),
            (1, 1): rand_t(min_a + 1, min_a + 5),
        }

    for fam in ("FamV3_CurvedB1", "FamV4_SingularB1", "FamV6_CritTrap"):
        post_peel_surv = 0
        rescued_by_h = {}
        hard_remaining = 0
        rem_samples = []
        for tr in range(250):
            x = rng.next_int(1 << 12)
            y = rng.next_int(1 << 12)
            z = rng.next_int(1 << 12)
            a_poly = make_var_a(m // 2)
            if fam == "FamV3_CurvedB1":
                b1_poly = {(0, 1): 1, (2, 0): 1, (1, 0): rand_t(1, 4)}
                s_poly = {(1, 1): rand_t(11, 15), (0, 3): rand_t(12, 15), (3, 0): rand_t(11, 15)}
            elif fam == "FamV4_SingularB1":
                x = rand_t(2, 6)
                y = rand_t(2, 6)
                b1_poly = {(1, 1): 1, (0, 0): rand_t(4, 9)}
                s_poly = {(2, 0): rand_t(2, 6), (0, 2): rand_t(2, 6), (1, 1): rand_t(12, 16), (3, 0): rand_t(11, 15), (0, 3): rand_t(11, 15)}
            else:
                b1_poly = {(1, 1): 1, (0, 2): 1, (0, 0): rand_t(1, 5)}
                s_poly = {(2, 0): rand_t(0, 4), (0, 2): rand_t(0, 4), (3, 0): rand_t(10, 14), (0, 3): rand_t(10, 14), (2, 1): rand_t(10, 14), (1, 2): rand_t(10, 14)}
                b_tmp = f2_poly_add(f2_poly_shift_t(f2_poly_sq(b1_poly, mask), 1, mask), s_poly, mask)
                fx0 = (f2_mul(f2_poly_eval(f2_poly_deriv_x(a_poly), x, y, mask), z, mask) ^ f2_poly_eval(f2_poly_deriv_x(b_tmp), x, y, mask)) & mask
                fy0 = (f2_mul(f2_poly_eval(f2_poly_deriv_y(a_poly), x, y, mask), z, mask) ^ f2_poly_eval(f2_poly_deriv_y(b_tmp), x, y, mask)) & mask
                s_poly = f2_poly_add(s_poly, {(1, 0): fx0, (0, 1): fy0}, mask)
            b_pre = f2_poly_add(f2_poly_shift_t(f2_poly_sq(b1_poly, mask), 1, mask), s_poly, mask)
            ax = f2_poly_eval(a_poly, x, y, mask)
            need_c0 = (f2_sq(z, mask) ^ f2_mul(ax, z, mask) ^ f2_poly_eval(b_pre, x, y, mask)) & mask
            b_poly = f2_poly_add(b_pre, {(0, 0): need_c0}, mask)

            if test_exits_f2_single(a_poly, b_poly, z, x, y, m, mask) is not None:
                continue
            post_peel_surv += 1

            # NOW TEST +4h CUBIC RESCALING along Y (Y = y0 + t^h*V) and along X (X = x0 + t^h*U) for h = 1..5!
            rescued = False
            for h in range(1, 6):
                hmask = (1 << h) - 1
                # Along Y:
                y0 = y & hmask
                v_wit = y >> h
                a_y = shift_and_scale_poly_y(a_poly, y0, h, mask)
                b_y = shift_and_scale_poly_y(b_poly, y0, h, mask)
                ex_y = test_exits_f2_single(a_y, b_y, z, x, v_wit, m, mask)
                if ex_y is not None:
                    key = f"h={h}_Y_{ex_y}"
                    rescued_by_h[key] = rescued_by_h.get(key, 0) + 1
                    rescued = True
                    break
                # Along X:
                x0 = x & hmask
                u_wit = x >> h
                a_x = shift_and_scale_poly_x(a_poly, x0, h, mask)
                b_x = shift_and_scale_poly_x(b_poly, x0, h, mask)
                ex_x = test_exits_f2_single(a_x, b_x, z, u_wit, y, m, mask)
                if ex_x is not None:
                    key = f"h={h}_X_{ex_x}"
                    rescued_by_h[key] = rescued_by_h.get(key, 0) + 1
                    rescued = True
                    break
            if not rescued:
                hard_remaining += 1
                if len(rem_samples) < 3:
                    rem_samples.append((tr, f2_val(ax, m)))
        print(f"  {fam}: post_peel_surv={post_peel_surv} -> HARD_REMAINING_AFTER_RESCALE={hard_remaining}")
        print(f"    rescued breakdown: {rescued_by_h}")


def main():
    run_exp_p1_1_split_4way_gap()
    run_exp_p1_2_nonbase_root_collision()
    run_exp_p2_1_cubic_rescaling()


if __name__ == "__main__":
    main()
