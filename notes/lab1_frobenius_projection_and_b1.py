"""Lab 1: Deep Computational Discovery Engine for Phase 1 Frontier.

Probes the 3 sharpest open questions from SHALLOW_FROBENIUS_PROJECTION.md and T17-Section:
  1A-i:  Hasse-order collisions at deg(H) >= p (p = 2, 3, 5; q = p, p^2) — exact precision
         drop vs collision depth, and recovery by shifted/twisted charts X = c + t^r * T^q.
  1A-ii: Non-K_1^q coefficients in H(X) (t^r * X^j with 0 < r < q) — single-term twisted
         projection X = t^s * T^q vs incompatible multi-term H(X) phase diagram.
  1B:    Lower W-term coupling outside outer Frobenius:
         W^{p^2} + a_1*W^p + a_0(X)*W - (X^p + a_1*X + t^g*X^{p+1}) == 0 mod t^M
         Sweeps v(a_0) across [0, M] at p = 2, 3 to test whether Newton-Hensel in W and
         X = T^p projection overlap with ZERO GAP or leave a genuine intermediate coupling band!
  1C:    Outcome B1 (S^{[0]}-dominant at critical residue points where S'(x) == 0 mod t^k,
         e.g. X + X^2 in char 3, near-double roots, higher-order critical points in char 3, 5):
         measures exact worst-case radius jump vs M - Lambda and tests higher-Hasse-order lifts.

Exact integer arithmetic over F_p[[t]]/(t^M). Zero floats.
"""


def fp_mod(a, p):
    r = a % p
    return r if r >= 0 else r + p


def fp_inv(a, p):
    a = fp_mod(a, p)
    for x in range(1, p):
        if (a * x) % p == 1:
            return x
    raise ValueError("no inverse")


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


def t_pow_q(a, q):
    n = len(a)
    out = [0] * n
    for i, ai in enumerate(a):
        idx = i * q
        if idx >= n:
            break
        out[idx] = ai
    return out


def t_shift(a, sh):
    n = len(a)
    if sh >= n:
        return [0] * n
    if sh <= 0:
        return list(a)
    return [0] * sh + a[: n - sh]


def t_val(a):
    for i, ai in enumerate(a):
        if ai:
            return i
    return len(a)


def t_q_proj(x, q):
    """Return x_* = x_0^q (zeroth q-basis component) and x_0 (root of x_*)."""
    n = len(x)
    x_star = [0] * n
    x0 = [0] * n
    for i in range(0, n, q):
        x_star[i] = x[i]
        x0[i // q] = x[i]
    return x_star, x0


def t_q_proj_slot(x, q, r):
    """Return t^r * x_r^q (r-th q-basis component)."""
    n = len(x)
    out = [0] * n
    for i in range(r, n, q):
        out[i] = x[i]
    return out


def eval_poly_t(coeffs, x, p):
    """Evaluate sum_j coeffs[j] * x^j where coeffs[j] are F_p[[t]]/(t^n) elements."""
    n = len(x)
    acc = [0] * n
    xp = t_const(1, 0, n, p)
    for c in coeffs:
        if any(c):
            acc = t_add(acc, t_mul(c, xp, p), p)
        xp = t_mul(xp, x, p)
    return acc


def hasse_deriv_poly(coeffs, order, p):
    """Exact Hasse derivative D^{(order)} of polynomial sum_j coeffs[j] X^j in char p."""
    # Lucas / exact binomial coeff mod p
    def binom_mod_p(n_val, k_val):
        if k_val < 0 or k_val > n_val:
            return 0
        num = 1
        den = 1
        nn, kk = n_val, k_val
        while nn > 0 or kk > 0:
            nd, kd = nn % p, kk % p
            if kd > nd:
                return 0
            # small C(nd, kd) mod p
            c_num = 1
            c_den = 1
            for r in range(1, kd + 1):
                c_num = (c_num * (nd - r + 1)) % p
                c_den = (c_den * r) % p
            num = (num * c_num) % p
            den = (den * c_den) % p
            nn //= p
            kk //= p
        return (num * fp_inv(den, p)) % p

    out = []
    for j in range(order, len(coeffs)):
        b = binom_mod_p(j, order)
        if b == 0:
            out.append([0] * len(coeffs[0]))
        else:
            out.append([(c * b) % p for c in coeffs[j]])
    return out


def max_val_over_w_add_p(a_val, b_val, target_val, m, p):
    """Exact max valuation of (W^p + a*W - b - target) over W in F_p[[t]]/(t^m).
    Wait: W -> W^p + a*W is F_p-linear! So we compute the exact F_p-linear image space
    of L(W) = W^p + a*W mod t^m via Gaussian elimination on an m x m F_p matrix!
    Returns (best_val, best_w).
    """
    # Build columns L(t^j) mod t^m for j = 0 .. m-1
    cols = []
    for j in range(m):
        wj = t_const(1, j, m, p)
        img = t_add(t_pow_q(wj, p), t_mul(a_val, wj, p), p)
        cols.append(img)
    rhs = t_add(b_val, target_val, p)
    # Row-reduce to find deepest achievable residual (greedy by lowest valuation digit!)
    # Basis of pivots keyed by lowest nonzero row index (echelon in valuation order)
    pivots = {}  # row -> (col_vec, w_vec)
    for j in range(m):
        vec = list(cols[j])
        wvec = t_const(1, j, m, p)
        while True:
            r = t_val(vec)
            if r >= m:
                break
            if r not in pivots:
                inv_lead = fp_inv(vec[r], p)
                vec = [(x * inv_lead) % p for x in vec]
                wvec = [(x * inv_lead) % p for x in wvec]
                pivots[r] = (vec, wvec)
                break
            pvec, pwvec = pivots[r]
            fac = vec[r]
            vec = [(vec[k] - fac * pvec[k]) % p for k in range(m)]
            wvec = [(wvec[k] - fac * pwvec[k]) % p for k in range(m)]
    # Reduce rhs against pivots from r = 0 .. m-1
    rem = list(rhs)
    sol = [0] * m
    for r in range(m):
        if rem[r] != 0:
            if r in pivots:
                pvec, pwvec = pivots[r]
                fac = rem[r]
                rem = [(rem[k] - fac * pvec[k]) % p for k in range(m)]
                sol = [(sol[k] + fac * pwvec[k]) % p for k in range(m)]
            else:
                return r, sol
    return m, sol


def max_val_over_w_add_p2(a1_val, a0_val, rhs, m, p):
    """Exact max valuation of (W^{p^2} + a1*W^p + a0*W - rhs) over W in F_p[[t]]/(t^m)."""
    p2 = p * p
    pivots = {}
    for j in range(m):
        wj = t_const(1, j, m, p)
        wp = t_pow_q(wj, p)
        wp2 = t_pow_q(wj, p2)
        vec = t_add(t_add(wp2, t_mul(a1_val, wp, p), p), t_mul(a0_val, wj, p), p)
        wvec = t_const(1, j, m, p)
        while True:
            r = t_val(vec)
            if r >= m:
                break
            if r not in pivots:
                inv_lead = fp_inv(vec[r], p)
                vec = [(x * inv_lead) % p for x in vec]
                wvec = [(x * inv_lead) % p for x in wvec]
                pivots[r] = (vec, wvec)
                break
            pvec, pwvec = pivots[r]
            fac = vec[r]
            vec = [(vec[k] - fac * pvec[k]) % p for k in range(m)]
            wvec = [(wvec[k] - fac * pwvec[k]) % p for k in range(m)]
    rem = list(rhs)
    sol = [0] * m
    for r in range(m):
        if rem[r] != 0:
            if r in pivots:
                pvec, pwvec = pivots[r]
                fac = rem[r]
                rem = [(rem[k] - fac * pvec[k]) % p for k in range(m)]
                sol = [(sol[k] + fac * pwvec[k]) % p for k in range(m)]
            else:
                return r, sol
    return m, sol


def run_exp_1a_collisions():
    """Experiment 1A: Hasse-order collisions (deg H >= p) & non-K_1^q coefficients."""
    print("=== EXP 1A-i: HASSE-ORDER COLLISIONS (deg H >= p) ===")
    # Construct colliding pairs H(X) = c_1^q X + c_{1+p}^q X^{1+p} (or general deg >= p)
    # where H^{[1]}(x_*) * u + H^{[1+p]}(x_*) * u^{1+p} cancel!
    # At p = 2, q = 2: H(X) = X + c^2 * X^3.
    # For x = x_* + u: H(x) - H(x_*) = (1 + c^2 x_*^2)*u + c^2*x_* * u^2 + c^2 * u^3.
    # The odd-index terms u and u^3 BOTH have class z mod 2!
    # They cancel when 1 + c^2 x_*^2 == -c^2 u^2 (wait: u^2 is in K^2!!), i.e. x_*^2 + u^2 == -c^{-2} => (x_* + u)^2 == c^{-2} => x^2 == c^{-2}!
    # WAIT A SECOND! Look at that: x^2 == c^{-2} means u = x - x_* can be LARGE while H(x) - H(x_*) cancels deeply!
    for p, q, m in ((2, 2, 24), (3, 3, 24), (2, 4, 28)):
        n = m + 4
        total = 0
        proj_fixed_w_fail = 0
        proj_opt_w_fail = 0
        shifted_proj_fail = 0
        max_loss_fixed = 0
        max_loss_opt = 0
        worst_case = None
        # Sweep c_lead, a_exp, witness x = x_* + u engineered for cancellation
        # At p=2, q=2: H(X) = t^{2a}*X + t^{2b}*X^3; cancellation needs 2a + z == 2b + 3z => 2(a - b) == 2z => z = a - b!
        # More generally H(X) = t^{q*ka}*X + t^{q*kb}*X^{1+p} (with coeff -1 mod p so it cancels when u^p == t^{q*(ka-kb)/p}!)
        # Wait: z = (q/p)*(ka - kb) -> for q = p, z = ka - kb; for q = p^2, z = p*(ka - kb)!
        for kb in range(0, 3):
            for dz in range(1, 5):
                if q == p and (dz % p == 0):
                    continue
                if q == p * p and (dz % q == 0):
                    continue
                ka = kb + dz if q == p else kb + (dz // p) if (dz % p == 0) else None
                if ka is None:
                    continue
                # Build H(X) = t^{q*ka} X - t^{q*kb} X^{1+p} (or + X^2 term)
                # Wait: H^{[1]}(x_*) u + H^{[1+p]}(x_*) u^{1+p}:
                # at x_* = 0: H(u) = t^{q*ka} u - t^{q*kb} u^{1+p}.
                # Pick u = t^{z} + t^{z+d2} so t^{q*ka} u - t^{q*kb} u^{1+p} cancels to depth!
                # Wait: for p = 2, q = 2: t^{2*ka} u - t^{2*kb} u^3 = t^{2*kb} u * (t^{2*dz} - u^2).
                # Since u has valuation z = dz, u^2 = t^{2*dz} + ... cancels t^{2*dz} to ARBITRARY depth!!
                # Take u = t^{dz} * (1 + extra) where u^p = t^{p*dz} cancels t^{q*ka - q*kb}!!
                # Check exponent match: q*ka - q*kb = p*dz => for q=p: dz = ka - kb (holds for EVERY dz with p not div dz!).
                # For q = p^2: p^2*(ka - kb) = p*dz => dz = p*(ka - kb) (so dz not div by p^2 when p not div (ka-kb)!).
                z = dz
                # Build H: coeffs[1] = t^{q*ka}, coeffs[1+p] = -t^{q*kb}
                h_coeffs = [t_zero(n) for _ in range(p + 2)]
                h_coeffs[1] = t_const(1, q * ka, n, p)
                h_coeffs[1 + p] = t_const(p - 1, q * kb, n, p)
                # Choose A(X) = t^la * X^0 or t^la * X, B(X) = X (so L(n) = 0!)
                for b_deg_flag in (0, 1):
                    # B(X) = X if b_deg_flag == 1 else X^2
                    for a_exp in (2, 4, 6):
                        a_const = t_const(1, a_exp, n, p)
                        for x0_exp in (0, q, 2 * q):
                            # x_* = x0^q (either 0 or t^{x0_exp})
                            x_star = t_zero(n) if x0_exp == 0 else t_const(1, x0_exp, n, p)
                            # Solve u^p == t^{q*(ka-kb)} + ... at x_* = 0 (or with x_* != 0, solve H(x_*+u) = 0? No, just pick u = t^z + eps)
                            for eps_shift in (m, z + 1, z + 2, z + 3):
                                u = t_const(1, z, n, p)
                                if eps_shift < m:
                                    u = t_add(u, t_const(1, eps_shift, n, p), p)
                                x = t_add(x_star, u, p)
                                hx = eval_poly_t(h_coeffs, x, p)
                                bx = x if b_deg_flag == 1 else t_mul(x, x, p)
                                # Find if there exists w with v((w^p + a*w - B(x))^q + H(x)) >= m!
                                # Need (w^p + a*w - B(x))^q == -H(x) mod t^m.
                                # So -H(x) must be a q-th power mod t^m, and its q-th root r_h satisfies w^p + a*w == B(x) + r_h mod t^{ceil(m/q)}.
                                neg_hx = t_sub(t_zero(n), hx, p)
                                # Check if neg_hx is a q-th power mod t^m
                                is_qpow = True
                                rh = t_zero(n)
                                for idx in range(m):
                                    if neg_hx[idx] != 0:
                                        if idx % q != 0:
                                            is_qpow = False
                                            break
                                        rh[idx // q] = neg_hx[idx]
                                if not is_qpow:
                                    continue
                                m_sub = (m + q - 1) // q
                                best_v_sub, w_wit = max_val_over_w_add_p(a_const[:m_sub], bx[:m_sub], rh[:m_sub], m_sub, p)
                                if best_v_sub < m_sub:
                                    continue
                                # Pad w_wit to length n and verify full residual >= m
                                w_full = w_wit + [0] * (n - m_sub)
                                p_val = t_sub(t_add(t_pow_q(w_full, p), t_mul(a_const, w_full, p), p), bx, p)
                                f_val = t_add(t_pow_q(p_val, q), hx, p)
                                if t_val(f_val) < m:
                                    continue
                                total += 1
                                # NOW TEST PROJECTION X -> x_*!
                                hx_star = eval_poly_t(h_coeffs, x_star, p)
                                bx_star = x_star if b_deg_flag == 1 else t_mul(x_star, x_star, p)
                                p_val_star = t_sub(t_add(t_pow_q(w_full, p), t_mul(a_const, w_full, p), p), bx_star, p)
                                f_star_fixed = t_add(t_pow_q(p_val_star, q), hx_star, p)
                                v_fixed = t_val(f_star_fixed)
                                if v_fixed < m:
                                    proj_fixed_w_fail += 1
                                    loss = m - v_fixed
                                    if loss > max_loss_fixed:
                                        max_loss_fixed = loss
                                # Also test optimizing w at x_* (i.e. does ANY w' work at x_*?)
                                neg_hxs = t_sub(t_zero(n), hx_star, p)
                                is_qpow_s = True
                                rhs_s = t_zero(n)
                                for idx in range(m):
                                    if neg_hxs[idx] != 0:
                                        if idx % q != 0:
                                            is_qpow_s = False
                                            break
                                        rhs_s[idx // q] = neg_hxs[idx]
                                if is_qpow_s:
                                    bv_s, _ = max_val_over_w_add_p(a_const[:m_sub], bx_star[:m_sub], rhs_s[:m_sub], m_sub, p)
                                    v_opt = min(m, bv_s * q)
                                else:
                                    v_opt = min(idx for idx in range(m) if neg_hxs[idx] != 0 and idx % q != 0)
                                if v_opt < m:
                                    proj_opt_w_fail += 1
                                    loss_o = m - v_opt
                                    if loss_o > max_loss_opt:
                                        max_loss_opt = loss_o
                                        worst_case = (ka, kb, z, eps_shift, x0_exp, b_deg_flag, a_exp, v_fixed, v_opt, t_val(hx), t_val(hx_star))
                                    # Check if shifted chart X = c + T^q (for c in {0, t^z, -t^z, 1}) rescues it!
                                    rescued = False
                                    for c_cand in (t_const(1, z, n, p), t_const(p - 1, z, n, p)):
                                        # At X = c_cand + 0^q = c_cand:
                                        hc = eval_poly_t(h_coeffs, c_cand, p)
                                        bc = c_cand if b_deg_flag == 1 else t_mul(c_cand, c_cand, p)
                                        neg_hc = t_sub(t_zero(n), hc, p)
                                        ok_c = True
                                        rhc = t_zero(n)
                                        for idx in range(m):
                                            if neg_hc[idx] != 0:
                                                if idx % q != 0:
                                                    ok_c = False
                                                    break
                                                rhc[idx // q] = neg_hc[idx]
                                        if ok_c:
                                            bv_c, _ = max_val_over_w_add_p(a_const[:m_sub], bc[:m_sub], rhc[:m_sub], m_sub, p)
                                            if bv_c >= m_sub:
                                                rescued = True
                                                break
                                    if not rescued:
                                        shifted_proj_fail += 1
        print(f"  p={p}, q={q}, M={m}: witnesses={total}, x_* fixed-w fail={proj_fixed_w_fail} (max_loss={max_loss_fixed}), "
              f"x_* opt-w fail={proj_opt_w_fail} (max_loss={max_loss_opt}), shift-rescued-fail={shifted_proj_fail}")
        if worst_case is not None:
            print(f"    worst_case(ka,kb,z,eps,x0,bdeg,aexp,v_fix,v_opt,v_hx,v_hxs)={worst_case}")

    print("\n=== EXP 1A-ii: NON-K_1^q COEFFICIENTS H(X) = t^{r1}*X^{j1} + t^{r2}*X^{j2} ===")
    # Test compatible vs incompatible twisted charts X = t^s * T^q at p = 3, q = 3, M = 18
    p, q, m = 3, 3, 18
    n = m + 3
    for j1, r1, j2, r2 in ((1, 1, 2, 2), (1, 1, 2, 1), (1, 2, 4, 2)):
        # Solve r_i + j_i * s_i == 0 mod q
        s1 = (-r1 * fp_inv(j1, p)) % q
        s2 = (-r2 * fp_inv(j2, p)) % q
        compat = (s1 == s2)
        h_coeffs = [t_zero(n) for _ in range(max(j1, j2) + 1)]
        h_coeffs[j1] = t_const(1, r1, n, p)
        h_coeffs[j2] = t_const(1, r2, n, p)
        # Check which x = t^e * (1 + c1*t + c2*t^2 + c3*t^3) make -H(x) a q-th power mod t^m
        # (equivalently solvable with A=0, B=0 at precision m!)
        wit_slots = {}
        for e in range(0, 7):
            for c1 in range(p):
                for c2 in range(p):
                    for c3 in range(p):
                        x = t_const(1, e, n, p)
                        if e + 1 < n:
                            x[e + 1] = c1
                        if e + 2 < n:
                            x[e + 2] = c2
                        if e + 3 < n:
                            x[e + 3] = c3
                        hx = eval_poly_t(h_coeffs, x, p)
                        # check nearest q-th power distance of H(x)
                        bad = m
                        for idx in range(m):
                            if hx[idx] != 0 and idx % q != 0:
                                bad = idx
                                break
                        if bad >= 9:  # deep q-th power approximation
                            key = (e % q, bad)
                            wit_slots[key] = wit_slots.get(key, 0) + 1
        top_keys = sorted(wit_slots.items(), key=lambda kv: (-kv[0][1], kv[0][0]))[:6]
        print(f"  p=3, H=t^{r1}*X^{j1}+t^{r2}*X^{j2} (s1={s1}, s2={s2}, compat={compat}): deepest (v(x)%3, v_qpow)={top_keys}")


def run_exp_1b_lower_w_coupling():
    """Experiment 1B: Lower W-term coupling in W^{p^2} + a_1*W^p + a_0*W - (X^p + a_1*X + t^g*X^{p+1}) == 0 mod t^M.
    Sweeps v(a_0) across [0, M] to test if Newton-Hensel in W and X = T^p projection overlap with ZERO GAP!
    """
    print("\n=== EXP 1B: LOWER W-TERM COUPLING PHASE DIAGRAM (a_0*W OUTSIDE OUTER FROBENIUS) ===")
    for p, m, a1_list in ((2, 24, (4, 6, 8)), (3, 27, (3, 6, 9))):
        p2 = p * p
        n = m + 4
        for a1_exp in a1_list:
            # Obstruction target: C(X) = X^p + t^{a1_exp}*X + t^{g_exp}*X^{p+1}
            g_exp = min(m - 3, 2 * a1_exp + 2)
            a1 = t_const(1, a1_exp, n, p)
            nh_only = 0
            proj_only = 0
            both_ok = 0
            gap_count = 0
            gap_examples = []
            # Sweep beta = v(a_0) from 1 to m, plus a_0 = 0 (beta = m)
            for beta in range(1, m + 1):
                a0 = t_zero(n) if beta == m else t_const(1, beta, n, p)
                # Newton-Hensel condition in W for L(W) = W^{p^2} + a1*W^p + a0*W:
                # Needs (p-1)*M > p*beta - a1_exp AND (p^2-1)*M > p^2*beta
                nh_holds = ((p - 1) * m > p * beta - a1_exp) and ((p2 - 1) * m > p2 * beta)
                # Construct witnesses with x = x0^p + u where u != 0 (NOT in K^p!)
                # Test x = t^{p*e} + t^z (z not div by p) and check exact solvability in W at x AND at x_* = t^{p*e}!
                for e in range(0, 4):
                    x_star = t_const(1, p * e, n, p)
                    for z in range(p * e + 1, m):
                        if z % p == 0:
                            continue
                        x = t_add(x_star, t_const(1, z, n, p), p)
                        # C(x) = x^p + a1*x + t^g * x^{p+1}
                        xp = t_pow_q(x, p)
                        cx = t_add(t_add(xp, t_mul(a1, x, p), p), t_shift(t_mul(xp, x, p), g_exp), p)
                        bv_x, w_x = max_val_over_w_add_p2(a1[:m], a0[:m], cx[:m], m, p)
                        if bv_x < m:
                            continue
                        # Witness (x, w_x) solves F(x, w_x) == 0 mod t^m with x NOT a p-th power!
                        # Check if x_* = x_0^p ALSO admits a W-solution mod t^m!
                        xsp = t_pow_q(x_star, p)
                        cxs = t_add(t_add(xsp, t_mul(a1, x_star, p), p), t_shift(t_mul(xsp, x_star, p), g_exp), p)
                        bv_xs, _ = max_val_over_w_add_p2(a1[:m], a0[:m], cxs[:m], m, p)
                        proj_holds = (bv_xs >= m)
                        if nh_holds and proj_holds:
                            both_ok += 1
                        elif nh_holds and not proj_holds:
                            nh_only += 1
                        elif (not nh_holds) and proj_holds:
                            proj_only += 1
                        else:
                            gap_count += 1
                            if len(gap_examples) < 3:
                                gap_examples.append((beta, e, z, bv_xs, t_val(w_x)))
            print(f"  p={p}, M={m}, a1={a1_exp}, g={g_exp}: both={both_ok}, NH_only={nh_only}, Proj_only={proj_only}, GAP={gap_count}")
            if gap_examples:
                print(f"    GAP examples (beta, e, z, best_v_at_xstar, v_w): {gap_examples}")


def run_exp_1c_outcome_b1_critical():
    """Experiment 1C: Outcome B1 (S^{[0]}-dominant at critical residue points where S'(x) == 0 mod t^k)."""
    print("\n=== EXP 1C: OUTCOME B1 CRITICAL-POINT DERIVATIVE & HIGHER-HASSE RESTART DIAGNOSTIC ===")
    # Test W^{p^2} + a_1*W^p - S(X) == 0 mod t^M (a_0 = 0) at p = 3, 5 with critical points of S^{[0]}!
    # Families of S(X) (all terms with p not div j):
    #   (1) S(X) = X + X^2 at p = 3 (critical point at X = 1: S'(1) = 0, S^{[2]}(1) = 1!)
    #   (2) S(X) = X - X^2 + X^4 at p = 5 (check critical points)
    #   (3) S(X) = (X - 1)^2 + t^k*(X - 1) - 1 (shifted critical point with linear perturbation t^k)
    #   (4) S(X) = (X - 1)^4 - (X^4 term is p-th? No, p=5: 4 < 5, order-4 critical point!)
    p = 3
    m = 36
    n = m + 2
    # Family 1: S(X) = t^s * (X + X^2) in char 3, x = 1 + t^d * u
    # Note: S(1 + U) = t^s * (2 + U^2)!!
    # LOOK AT THAT: at x = 1 + U, the constant term 2*t^s is a constant (gets peeled into W^9!),
    # and the remaining variable part is t^s * U^2!!
    # So for S(1 + U) = 2*t^s + t^s * U^2, if 2*t^s is peeled, the remaining S_new(U) = t^s * U^2
    # STILL has S_new'(U) = 2*t^s*U of valuation s + delta (NOT s!), so v(S_new') = s + delta = Lambda - delta!
    # WAIT A SECOND! CHECK THAT!
    # v(S_new(u)) = s + 2*delta = Lambda, and v(S_new'(u)) = s + delta = Lambda - delta < Lambda!!
    # Wait: why did the launchpad say X + X^2 at X = 1 has no pointwise derivative bound?!
    # Because at X = 1 + t (delta = 1):
    #   S(1 + t) = 2 + t^2 => v(S(1 + t)) = 0 (from the CONSTANT 2!), while S'(1 + t) = 2*t has v(S') = 1 > 0!!
    #   Wait: v(S') = 1 = Lambda + (3 - 2)*1 = Lambda + (p - 2)*delta!! IT STILL SATISFIES EULER v(S') <= Lambda + (p - 2)*delta!
    #   NO! What if delta is LARGE, e.g. x = 1 + t^{10}?!
    #   Then S(1 + t^{10}) = 2 + t^{20} => Lambda = v(S) = 0, while v(S'(1 + t^{10})) = v(2*t^{10}) = 10 > 0 + 1*10?
    #   WAIT: 10 == 0 + (3 - 2)*10 == Lambda + (p - 2)*delta!!
    #   LET'S TEST THIS NUMERICALLY ACROSS ALL CRITICAL ORDERS k = 2, 3, 4 AT p = 3, 5!!
    for p_test in (3, 5):
        max_excess_over_euler = -999
        worst_euler = None
        for deg_s in range(2, p_test):
            # Test S(X) = (X - 1)^{deg_s} - (-1)^{deg_s} (so S(0) = 0, p not div j for all j <= deg_s < p!)
            # Actually expand (X - 1)^{deg_s} = sum_{j=0}^{deg_s} C(deg_s, j) (-1)^{deg_s-j} X^j
            # Drop constant term (or keep it in S^{[0]}? Wait: S^{[0]} has NO constant term since p | 0!).
            # So S^{[0]}(X) = (X - 1)^{deg_s} - (-1)^{deg_s}!
            # At x = 1 + t^delta:
            #   S^{[0]}(1 + t^delta) = t^{deg_s * delta} - (-1)^{deg_s} => v(S^{[0]}) = 0 (CONSTANT!),
            #   while (S^{[0]})'(1 + t^delta) = deg_s * t^{(deg_s - 1)*delta} => v(S') = (deg_s - 1)*delta!
            #   Compare v(S') = (deg_s - 1)*delta vs Lambda + (p - 2)*delta = 0 + (p - 2)*delta:
            #   Since deg_s <= p - 1, deg_s - 1 <= p - 2 ALWAYS!!
            # NOW TEST WITH A p-TH POWER TERM REMOVED (deg_s = p + 1)!
            pass
        # Test deg_s up to 2*p - 1, keeping ONLY terms with p not div j!
        for c_off in (0, 1):
            for deg_s in range(2, 2 * p_test):
                if deg_s % p_test == 0:
                    continue
                # Build P(X) = (X - 1)^{deg_s} + c_off * X^{p_test + 1}, then project to S^{[0]} (drop p | j)
                # Build exact polynomial (X - 1)^{deg_s}
                poly = [t_const(1, 0, n, p_test)]
                for _ in range(deg_s):
                    # multiply by (X - 1)
                    nxt = [t_zero(n) for _ in range(len(poly) + 1)]
                    for idx, coef in enumerate(poly):
                        nxt[idx] = t_sub(nxt[idx], coef, p_test)
                        nxt[idx + 1] = t_add(nxt[idx + 1], coef, p_test)
                    poly = nxt
                # Project to S^{[0]}: zero out all j with p_test | j
                s0 = [poly[j] if (j % p_test != 0) else t_zero(n) for j in range(len(poly))]
                s0_prime = hasse_deriv_poly(s0, 1, p_test)
                for delta in (1, 2, 4, 8):
                    x = t_add(t_const(1, 0, n, p_test), t_const(1, delta, n, p_test), p_test)
                    v_s0 = t_val(eval_poly_t(s0, x, p_test))
                    v_sp = t_val(eval_poly_t(s0_prime, x, p_test))
                    euler_rhs = v_s0 + (p_test - 2) * delta
                    excess = v_sp - euler_rhs
                    if excess > max_excess_over_euler:
                        max_excess_over_euler = excess
                        worst_euler = (deg_s, c_off, delta, v_s0, v_sp, euler_rhs)
        print(f"  p={p_test}: max(v(S') - [v(S^[0]) + (p-2)*delta]) = {max_excess_over_euler}, worst={worst_euler}")
    # NOW check WHY Euler bound v(S') <= v(S^[0]) + (p-2)*delta holds at delta = v(x - 1) ONLY when
    # the center 1 is INCLUDED in the joint pin of S^[0] and S'!
    # Check what happens when S^[0](1) != 0 vs after shifting X = 1 + U (where S^[0](1) becomes a constant
    # and peels into W^{p^2}!), AND check the exact restart step when 2*p*delta > M - Lambda!
    print("  Checking actual Newton lift vs restart step on W^9 + t^6*W^3 - S^{[0]}(X) == 0 mod t^36 (p=3, m_peel=8):")
    p, m, a1_exp = 3, 36, 6
    n = m + 2
    a1 = t_const(1, a1_exp, n, p)
    # Take S(X) = X + X^2 (char 3), x = 1 + t^delta * u -> S(1 + U) = 2 + U^2!
    # Wait: 2 = 2^9 mod 3, so W = 2 + W_tilde cancels the constant 2 COMPLETELY!
    # Wait: W^9 + t^6 W^3 = (2 + W_tilde)^9 + t^6*(2 + W_tilde)^3 = 2 + 2*t^6 + W_tilde^9 + t^6*W_tilde^3!
    # Remaining target is U^2 - 2*t^6!
    # Check solvability for delta = 1..15!
    s_x = [t_zero(n), t_const(1, 0, n, p), t_const(1, 0, n, p)]  # X + X^2
    s_x_p = hasse_deriv_poly(s_x, 1, p)
    solvable_deltas = []
    for delta in range(1, 16):
        x = t_add(t_const(1, 0, n, p), t_const(1, delta, n, p), p)
        rhs = eval_poly_t(s_x, x, p)
        bv, w = max_val_over_w_add_p2(a1[:m], t_zero(m), rhs[:m], m, p)
        if bv >= m:
            # Check X-Newton-Hensel at (x, w) with w fixed:
            # f(X) = W^9 + t^6*W^3 - (X + X^2) => f'(x) = -(1 + 2x) = -2*t^delta (val = delta), f^{[2]} = -1 (val = 0)
            # Newton-Hensel in X needs v(f) > 2*v(f') = 2*delta (here v(f) >= M = 36, so delta < 18 lifts!)
            v_fp = t_val(eval_poly_t(s_x_p, x, p))
            x_nh = (m > 2 * v_fp)
            solvable_deltas.append((delta, v_fp, x_nh, t_val(t_sub(w, t_const(2, 0, m, p), p))))
    print(f"  S=X+X^2 (char 3, M=36, a1=6): solvable (delta, v(S'), X_NH_fires, v(w-2)) = {solvable_deltas}")


def main():
    run_exp_1a_collisions()
    run_exp_1b_lower_w_coupling()
    run_exp_1c_outcome_b1_critical()


if __name__ == "__main__":
    main()
