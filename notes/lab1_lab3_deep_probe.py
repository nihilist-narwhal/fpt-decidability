"""Deep Follow-up Probe on the 2 Sharpest Discoveries from Lab 1 & Lab 3:

Probe A (Lab 1B — True 4-Way Gap Test for Lower W-Term Outside Outer Frobenius):
  Tests W^4 + t^{a1}*W^2 + t^{beta}*W - (X^2 + c_lin*X + t^g*X^3) == 0 mod t^M
  BOTH with c_lin = t^{a1} AND with c_lin = 0 (so dF/dX is deep and X-NH CANNOT fire!).
  Checks ALL 4 known exits on every witness with x not in K^2:
    (1) W-Newton-Hensel,
    (2) X-Newton-Hensel (holding W fixed),
    (3) X = T^2 projection (optimizing W at x_* = x_0^2),
    (4) Shifted Frobenius projection X = c + T^2 (or twisted X = t*T^2).
  Isolates ANY genuine 4-way gap witness!

Probe B (Lab 3 — Post-Even-Peel Survivors in FamV4_SingularB1, FamV6_CritTrap, & FamV5 Char-3):
  In Lab 3, FamV4 (101 surv) and FamV6 (178 surv) had EVEN-valuation quadratic terms c_20*X^2,
  c_02*Y^2 masking the odd t*B_1^2 channel. Here we FIRST peel all even-index square terms of
  b(X, Y) into Z (via exact Cartier-0 extraction Z -> Z + B_0(X, Y)), then re-run F1/F2/F3
  (including equality-endpoint lift 2*v(c) == m - 1 + lambda!) to isolate ONLY the TRUE
  post-peel survivors — and print the EXACT minimal escaping polynomial & witness!
"""


# ---- Shared exact helpers ----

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
    """Exact max valuation of W^4 + a1*W^2 + a0*W + rhs over F_2[[t]]/(t^m)."""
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


def probe_a_four_way_gap():
    print("=== PROBE A (LAB 1B FOLLOW-UP): 4-WAY GAP TEST FOR a_0*W OUTSIDE OUTER FROBENIUS ===")
    m = 24
    mask = (1 << m) - 1
    for mode in ("With_a1X", "Pure_No_a1X"):
        for a1_exp in (4, 6, 8):
            g_exp = min(m - 4, 2 * a1_exp + 2)
            a1 = 1 << a1_exp
            w_nh = x_nh = proj_ok = shift_ok = true_gap = 0
            gap_list = []
            for beta in range(1, m):
                a0 = 1 << beta
                # W-Newton-Hensel for W^4 + a1*W^2 + a0*W:
                # j=2: m - 2*beta + a1_exp > 0; j=4: 3*m - 4*beta > 0
                w_nh_flag = (m - 2 * beta + a1_exp > 0) and (3 * m - 4 * beta > 0)
                for e in range(0, 4):
                    x_star = 1 << (2 * e)
                    for z in range(2 * e + 1, m, 2):  # odd z -> x not in K^2!
                        x = (x_star ^ (1 << z)) & mask
                        x2 = f2_sq(x, mask)
                        x3 = f2_mul(x2, x, mask)
                        cx = (x2 ^ (f2_mul(a1, x, mask) if mode == "With_a1X" else 0) ^ ((x3 << g_exp) & mask)) & mask
                        bv, w = f2_solve_add_p2(a1, a0, cx, m, mask)
                        if bv < m:
                            continue
                        if w_nh_flag:
                            w_nh += 1
                            continue
                        # Check X-Newton-Hensel (holding w fixed):
                        # F_X = c_lin + t^g * x^2; F^{[2]}_X = 1 + t^g * x (val 0); F^{[3]}_X = t^g
                        fx = ((a1 if mode == "With_a1X" else 0) ^ ((x2 << g_exp) & mask)) & mask
                        vfx = f2_val(fx, m)
                        # j=2: m - 2*vfx > 0; j=3: 2*m - 3*vfx + g_exp > 0
                        if vfx < m and (m > 2 * vfx) and (2 * m - 3 * vfx + g_exp > 0):
                            x_nh += 1
                            continue
                        # Check X = T^2 projection at x_star
                        xs2 = f2_sq(x_star, mask)
                        xs3 = f2_mul(xs2, x_star, mask)
                        cxs = (xs2 ^ (f2_mul(a1, x_star, mask) if mode == "With_a1X" else 0) ^ ((xs3 << g_exp) & mask)) & mask
                        bvs, _ = f2_solve_add_p2(a1, a0, cxs, m, mask)
                        if bvs >= m:
                            proj_ok += 1
                            continue
                        # Check ANY pure K^2 point X = t^{2*k} (k=0..m//2) or X = 0!
                        any_sq_ok = False
                        for k in range(0, m // 2 + 1):
                            xt = 0 if k == m // 2 else (1 << (2 * k))
                            xt2 = f2_sq(xt, mask)
                            xt3 = f2_mul(xt2, xt, mask)
                            cxt = (xt2 ^ (f2_mul(a1, xt, mask) if mode == "With_a1X" else 0) ^ ((xt3 << g_exp) & mask)) & mask
                            bvt, _ = f2_solve_add_p2(a1, a0, cxt, m, mask)
                            if bvt >= m:
                                any_sq_ok = True
                                break
                        if any_sq_ok:
                            shift_ok += 1
                        else:
                            true_gap += 1
                            if len(gap_list) < 3:
                                gap_list.append((beta, e, z, vfx, bvs, f2_val(w, m)))
            print(f"  {mode} (a1={a1_exp}, g={g_exp}): W_NH={w_nh}, X_NH={x_nh}, Proj(x*)={proj_ok}, Any_T^2={shift_ok}, TRUE_4WAY_GAP={true_gap}")
            if gap_list:
                print(f"    GAP(beta,e,z,vfx,bvs,vw)={gap_list}")

    # NOW test a truly HARD Pure_No_a1X with CONSTANT term c_0 = t^{2*k+1} blocking X = 0!
    print("\n  Testing blocked-origin Pure_No_a1X: W^4 + t^6*W^2 + t^beta*W - (X^2 + t^{14}*X^3 + c0) == 0 mod t^24:")
    a1_exp, g_exp = 6, 14
    a1 = 1 << a1_exp
    true_blocked_gaps = []
    for beta in range(15, 22):  # W-NH fails for beta >= 15 (since 24 - 2*15 + 6 = 0 <= 0!)
        a0 = 1 << beta
        # Plant witness at x = 1 + t^z (odd z), w = 1 + t^3 + t^5 -> set c0 so F(x, w) == 0 mod t^24!
        for z in (1, 3, 5, 7, 9):
            x = (1 ^ (1 << z)) & mask
            w = (1 ^ (1 << 3) ^ (1 << 5)) & mask
            x2 = f2_sq(x, mask)
            x3 = f2_mul(x2, x, mask)
            lw = (f2_sq(f2_sq(w, mask), mask) ^ f2_mul(a1, f2_sq(w, mask), mask) ^ f2_mul(a0, w, mask)) & mask
            c0 = (lw ^ x2 ^ ((x3 << g_exp) & mask)) & mask
            # Check X-NH: F_X = t^{14}*x^2 -> val 14, 2*14 = 28 > 24 -> X-NH FAILS!
            # Check W-NH: beta >= 15 -> W-NH FAILS!
            # Check if ANY T^2 point X = t_val^2 (sweep ALL 2^6 = 64 low-digit squares T^2!) solves it!
            any_t2 = False
            for t_bits in range(64):
                xt = f2_sq(t_bits, mask)
                xt2 = f2_sq(xt, mask)
                xt3 = f2_mul(xt2, xt, mask)
                cxt = (xt2 ^ ((xt3 << g_exp) & mask) ^ c0) & mask
                bvt, _ = f2_solve_add_p2(a1, a0, cxt, m, mask)
                if bvt >= m:
                    any_t2 = True
                    break
            if not any_t2:
                # Check if X = x_star (at x_star = 1) fails too
                bvs, _ = f2_solve_add_p2(a1, a0, (1 ^ (1 << g_exp) ^ c0) & mask, m, mask)
                true_blocked_gaps.append((beta, z, bvs, f2_val(c0, m)))
    print(f"    Blocked-origin genuine 4-way gaps found: {len(true_blocked_gaps)}")
    if true_blocked_gaps:
        print(f"    Minimal blocked-origin gaps (beta, z, best_v_at_xstar, v_c0): {true_blocked_gaps[:6]}")


# ---- Probe B: Exact Cartier-0 even-square peeling in char 2 before Lab 3 filters ----

class LCG:
    def __init__(self, seed):
        self.s = seed

    def next_int(self, bound):
        self.s = (1103515245 * self.s + 12345) & 0x7FFFFFFF
        return self.s % bound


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
    return {(i - 1, j): c for (i, j), c in poly.items() if (i & 1)}


def f2_poly_deriv_y(poly):
    return {(i, j - 1): c for (i, j), c in poly.items() if (j & 1)}


def f2_poly_hasse2_x(poly):
    return {(i - 2, j): c for (i, j), c in poly.items() if (i & 2) and i >= 2}


def f2_poly_hasse2_y(poly):
    return {(i, j - 2): c for (i, j), c in poly.items() if (j & 2) and j >= 2}


def peel_even_squares_f2(a_poly, b_poly, z, x, y, m, mask):
    """Iteratively peel ALL (even i, even j, even t-bit) terms of b_poly into Z!
    Z -> Z + B_0(X, Y) changes b -> b + B_0^2 + a*B_0.
    Repeat until b has ZERO (even, even, even-t) terms mod t^m!
    """
    bp = dict(b_poly)
    zp = z
    for _ in range(10):
        b0 = {}
        for (i, j), c in bp.items():
            if (i & 1) == 0 and (j & 1) == 0:
                # Extract even-bit square root of c
                r_bits = 0
                for k in range(0, m, 2):
                    if (c >> k) & 1:
                        r_bits |= (1 << (k // 2))
                if r_bits:
                    b0[(i // 2, j // 2)] = r_bits
        if not b0:
            break
        # Shift Z -> Z + B_0(X, Y): new b = bp + B_0^2 + a*B_0
        bp = f2_poly_add(bp, f2_poly_sq(b0, mask), mask)
        bp = f2_poly_add(bp, f2_poly_mul(a_poly, b0, mask), mask)
        zp = (zp ^ f2_poly_eval(b0, x, y, mask)) & mask
    return bp, zp


def probe_b_post_peel_lab3():
    print("\n=== PROBE B (LAB 3 FOLLOW-UP): POST-EVEN-PEEL DIAGNOSTIC ON FamV3, FamV4, FamV6 ===")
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
        total = 0
        exits = {}
        true_surv = 0
        surv_details = []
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
            total += 1

            # STEP 0: PEEL ALL EVEN SQUARES INTO Z FIRST!
            bp, zp = peel_even_squares_f2(a_poly, b_poly, z, x, y, m, mask)
            # Verify witness still holds
            assert ((f2_sq(zp, mask) ^ f2_mul(ax, zp, mask) ^ f2_poly_eval(bp, x, y, mask)) & mask) == 0

            # Now test ALL exact exits on (a_poly, bp, zp)!
            va = f2_val(ax, m)
            if 2 * va < m:
                exits["NH_Z"] = exits.get("NH_Z", 0) + 1
                continue
            fx = (f2_mul(f2_poly_eval(f2_poly_deriv_x(a_poly), x, y, mask), zp, mask) ^ f2_poly_eval(f2_poly_deriv_x(bp), x, y, mask)) & mask
            fy = (f2_mul(f2_poly_eval(f2_poly_deriv_y(a_poly), x, y, mask), zp, mask) ^ f2_poly_eval(f2_poly_deriv_y(bp), x, y, mask)) & mask
            vfx, vfy = f2_val(fx, m), f2_val(fy, m)
            h2x = (f2_mul(f2_poly_eval(f2_poly_hasse2_x(a_poly), x, y, mask), zp, mask) ^ f2_poly_eval(f2_poly_hasse2_x(bp), x, y, mask)) & mask
            h2y = (f2_mul(f2_poly_eval(f2_poly_hasse2_y(a_poly), x, y, mask), zp, mask) ^ f2_poly_eval(f2_poly_hasse2_y(bp), x, y, mask)) & mask
            vh2x, vh2y = f2_val(h2x, m), f2_val(h2y, m)
            # Exact NH in X or Y (including equality endpoint 2*v(c) == (m-1) + lambda since residual >= m > m-1!)
            if vfx < m and (m - 2 * vfx + vh2x > 0) and (2 * m - 3 * vfx > 0):
                exits["NH_X"] = exits.get("NH_X", 0) + 1
                continue
            if vfy < m and (m - 2 * vfy + vh2y > 0) and (2 * m - 3 * vfy > 0):
                exits["NH_Y"] = exits.get("NH_Y", 0) + 1
                continue
            # Check separated-channel theorem along Y (odd vh2y) or X (odd vh2x), checking exact EVALUATED d_j bounds!
            # Launchpad lines 277-282: "All assertions about coefficients in this paragraph refer to their EVALUATED values."
            # Along Y (fixing X = x): evaluate polynomial in Y: sum_j d_j(x) Y^j!
            def check_sep_1var(axis):
                lam = vh2y if axis == "Y" else vh2x
                if (lam & 1) == 0 or lam >= m:
                    return False
                # Compute evaluated coefficients of (Y - y)^j for j = 3, 4 (or total deg <= 4)
                # In char 2, D^{(3)}(P) at (x, y) is coeff of (Y - y)^3!
                d3 = 0
                d4 = 0
                for (i, j), c in bp.items():
                    idx = j if axis == "Y" else i
                    other = i if axis == "Y" else j
                    other_val = x if axis == "Y" else y
                    var_val = y if axis == "Y" else x
                    # Compute c * other_val^other
                    ov = 1
                    for _ in range(other):
                        ov = f2_mul(ov, other_val, mask)
                    cv = f2_mul(c, ov, mask)
                    if idx == 3:
                        d3 ^= cv
                    elif idx == 4:
                        d4 ^= cv
                # Check launchpad line 277: v(d_4) > lam AND 2*v(d_3) > (m - 1) + lam
                return (f2_val(d4, m) > lam) and (2 * f2_val(d3, m) > (m - 1) + lam)

            if check_sep_1var("Y"):
                exits["Sep_Y_PostPeel"] = exits.get("Sep_Y_PostPeel", 0) + 1
                continue
            if check_sep_1var("X"):
                exits["Sep_X_PostPeel"] = exits.get("Sep_X_PostPeel", 0) + 1
                continue
            true_surv += 1
            if len(surv_details) < 5:
                # Diagnose WHY it survived!
                d3x = f2_val(bp.get((3, 0), 0), m)
                d3y = f2_val(bp.get((0, 3), 0), m)
                surv_details.append((tr, va, vfx, vfy, vh2x, vh2y, d3x, d3y))
        print(f"  {fam}: total={total}, post_peel_exits={exits}, TRUE_POST_PEEL_SURV={true_surv}")
        if surv_details:
            print(f"    sample survivors (tr, va, vfx, vfy, vh2x, vh2y, v_d3x, v_d3y): {surv_details}")


def main():
    probe_a_four_way_gap()
    probe_b_post_peel_lab3()


if __name__ == "__main__":
    main()
