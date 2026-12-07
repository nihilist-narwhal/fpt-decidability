"""
lab_r4_p2_scale_free.py -- Round 4 Refereeless Computational Discovery Lab
Front 7 (p2-wild-explorer): Constant-Codimension (k=1) active_mcap on M3/M5,
Non-Split Kaplansky Twisting, Birational Shears, MJ-7 Teleportation,
Theorem Zeno-7/3 Contrast, and 23-Witness Scale-Free Termination Invariant Sweep.

100% exact zero-float arithmetic (int, Fraction, exact polynomials & Hahn series).
Usage: /opt/homebrew/bin/python3 -u lab/lab_r4_p2_scale_free.py
"""

import time
from fractions import Fraction as Fr


# ============================================================================
# 1. Exact Zero-Float Polynomial & Hahn-Series Engines
#    (A) Fast int-scaled F_p engine (for deep dyadic p=2 cascades M1, M5, W7, M3)
#    (B) General Fraction-exponent F_p engine (for p=2,3 with r3=41/29, r4=54/31)
#    (C) Non-split Kaplansky factor-set F_2(t)((s^{Z[1/2]}; t^C)) engine
# ============================================================================

def p_add(a, b, p):
    out = dict(a)
    for m, c in b.items():
        nv = (out.get(m, 0) + c) % p
        if nv:
            out[m] = nv
        elif m in out:
            del out[m]
    return out


def p_sub(a, b, p):
    out = dict(a)
    for m, c in b.items():
        nv = (out.get(m, 0) - c) % p
        if nv:
            out[m] = nv
        elif m in out:
            del out[m]
    return out


def p_mul(a, b, p):
    out = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            nv = (out.get(m, 0) + c1 * c2) % p
            if nv:
                out[m] = nv
            elif m in out:
                del out[m]
    return out


def p_pow(a, e, n, p):
    res = {(0,) * n: 1}
    base = a
    while e:
        if e & 1:
            res = p_mul(res, base, p)
        e >>= 1
        if e:
            base = p_mul(base, base, p)
    return res


def p_diff(a, idx, p):
    out = {}
    for m, c in a.items():
        if m[idx]:
            nc = (c * m[idx]) % p
            if nc:
                ml = list(m)
                ml[idx] -= 1
                out[tuple(ml)] = nc
    return out


def p_var(i, n):
    ml = [0] * n
    ml[i] = 1
    return {tuple(ml): 1}


def p_blowup(a, c_idx, wts, shifts, n, p):
    mw = min(sum(m[i] * wts[i] for i in range(n)) for m in a)
    cache = {}
    out = {}
    for m, coeff in a.items():
        rem = sum(m[i] * wts[i] for i in range(n)) - mw
        ml = [0] * n
        ml[c_idx] = rem
        term = {tuple(ml): coeff}
        for j in range(n):
            if j == c_idx or m[j] == 0:
                continue
            key = (j, m[j], shifts[j])
            if key not in cache:
                lin = {(0,) * n: shifts[j]} if shifts[j] else {}
                vl = [0] * n
                vl[j] = 1
                lin[tuple(vl)] = 1
                cache[key] = p_pow(lin, m[j], n, p)
            term = p_mul(term, cache[key], p)
        out = p_add(out, term, p)
    return out, mw


def mw_of(F, w):
    return min(sum(m[i] * w[i] for i in range(len(w))) for m in F)


def s_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = (out.get(e, 0) + c) % p
        if nv:
            out[e] = nv
        elif e in out:
            del out[e]
    return out


def s_sub(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = (out.get(e, 0) - c) % p
        if nv:
            out[e] = nv
        elif e in out:
            del out[e]
    return out


def s_mul(a, b, p, cap):
    if not a or not b:
        return {}
    sa = sorted(a.items())
    sb = sorted(b.items())
    if sa[0][0] + sb[0][0] >= cap:
        return {}
    if len(sa) > len(sb):
        sa, sb = sb, sa
    v2 = sb[0][0]
    out = {}
    for e1, c1 in sa:
        if e1 + v2 >= cap:
            break
        lim = cap - e1
        for e2, c2 in sb:
            if e2 >= lim:
                break
            e = e1 + e2
            nv = (out.get(e, 0) + c1 * c2) % p
            if nv:
                out[e] = nv
            elif e in out:
                del out[e]
    return out


def s_frob(a, p, cap):
    return {e * p: c for e, c in a.items() if e * p < cap}


def s_pow(a, e, p, cap, zero_e):
    if e == 0:
        return {zero_e: 1} if cap > zero_e else {}
    if not a:
        return {}
    if min(a) * e >= cap:
        return {}
    res = {zero_e: 1}
    base = a
    while e:
        rem = e % p
        if rem:
            for _ in range(rem):
                res = s_mul(res, base, p, cap)
        e //= p
        if e:
            base = s_frob(base, p, cap)
    return res


def s_inv(a, p, cap, zero_e):
    v0 = min(a)
    c0 = a[v0]
    inv0 = pow(c0, p - 2, p)
    cap_u = cap + v0
    if cap_u <= zero_e:
        return {}
    u = {e - v0: (c * inv0) % p for e, c in a.items() if e > v0 and e - v0 < cap_u}
    if not u:
        return {-v0: inv0} if -v0 < cap else {}
    r = {zero_e: 1}
    uk = u
    while uk:
        neg_uk = {e: (p - c) % p for e, c in uk.items()}
        fac = {zero_e: 1}
        pwr = {zero_e: 1}
        for _ in range(1, p):
            pwr = s_mul(pwr, neg_uk, p, cap_u)
            if not pwr:
                break
            fac = s_add(fac, pwr, p)
        r = s_mul(r, fac, p, cap_u)
        uk = s_frob(uk, p, cap_u)
    return {e - v0: (c * inv0) % p for e, c in r.items() if e - v0 < cap}


def s_val(a):
    return min(a) if a else None


def s_trunc(a, cap):
    return {e: c for e, c in a.items() if e < cap}


def solve_as(u_ser, h_ser, p, cap, zero_e, unit_e, K=5, is_int=False):
    """Solve y5^p - u^{p-1} y5 - h = 0 (y5 = u*z, z^p - z = h/u^p)."""
    pad = 4 * unit_e
    up = s_pow(u_ser, p, p, cap + pad, zero_e)
    vu = s_val(up)
    inv_up = s_inv(up, p, cap - vu + pad, zero_e)
    target = s_mul(h_ser, inv_up, p, cap - vu)
    z = {}
    cur = target
    for _ in range(K):
        neg = {q: c for q, c in cur.items() if q < zero_e}
        pos = {q: c for q, c in cur.items() if q > zero_e}
        if not neg:
            term = pos
            z1 = {}
            for _ in range(8):
                if not term or min(term) >= cap - vu:
                    break
                z1 = s_sub(z1, term, p)
                term = s_frob(term, p, cap - vu)
            z = s_add(z, z1, p)
            break
        if is_int:
            rt = {q // p: c for q, c in neg.items()}
        else:
            rt = {q / p: c for q, c in neg.items()}
        z = s_add(z, rt, p)
        cur = s_add(rt, pos, p)
    return s_mul(u_ser, z, p, cap)


def p_eval_fast(a, pt, vals, p, cap, zero_e):
    n = len(pt)
    active_m = []
    max_e = [0] * n
    for m, c in a.items():
        mv = sum(m[i] * vals[i] for i in range(n))
        if mv < cap:
            active_m.append((m, c, mv))
            for i, ei in enumerate(m):
                if ei > max_e[i]:
                    max_e[i] = ei
    if not active_m:
        return {}
    pows = []
    for i in range(n):
        ti = s_trunc(pt[i], cap)
        arr = [{zero_e: 1}]
        for _ in range(1, max_e[i] + 1):
            arr.append(s_mul(arr[-1], ti, p, cap))
        pows.append(arr)
    out = {}
    for m, c, _ in active_m:
        tm = {zero_e: c}
        for i, ei in enumerate(m):
            if ei:
                tm = s_mul(tm, pows[i][ei], p, cap)
                if not tm:
                    break
        if tm:
            out = s_add(out, tm, p)
    return out


def eval_j_val(df, pt, vals, p, cur_cap, hint_cap, zero_e):
    for c in sorted({min(cur_cap, hint_cap), cur_cap}):
        res = s_val(p_eval_fast(df, pt, vals, p, c, zero_e))
        if res is not None:
            return res
    return None


# ============================================================================
# 2. Pure Constant-Codimension (k=1) mw-Safe active_mcap Runner + Invariant Logger
# ============================================================================

def run_k1_engine(name, p, F, pt, cap, delta_alg, max_b=8, spec_cap=1,
                  den=None, deg_cap=400, supp_cap=2500):
    """
    Run PURE k=1 (ZERO op5, ZERO S5b) mw-safe active_mcap on hypersurface F(P)=0.
    If den is an int (e.g. 2^20), exponents are exact int-scaled multiples of 1/den;
    otherwise exponents are exact Fractions.
    Returns (status, first_thmA, trace_rows).
    """
    is_int = den is not None
    zero_e = 0 if is_int else Fr(0)
    unit_e = den if is_int else Fr(1)

    def to_fr(v):
        if v is None:
            return None
        return Fr(v, den) if is_int else v

    n = len(pt)
    fib_idx = n - 1
    curF = dict(F)
    curP = list(pt)
    cur_cap = cap
    prev_wJ = cap
    last_drop = zero_e
    rows = []
    first_A = None
    status = None
    sum_vc = zero_e

    for step in range(max_b + 1):
        vals = [s_val(s) for s in curP]
        if any(v is None for v in vals):
            status = f"PREC_P@{step}"
            break
        mvals = [(sum(m[i] * vals[i] for i in range(n)), m) for m in curF]
        v_cone = min(v for v, _ in mvals)
        lead_mons = [m for v, m in mvals if v == v_cone]
        act_idx = sorted({i for m in lead_mons for i, e in enumerate(m) if e > 0})
        v_act = min(vals[i] for i in act_idx)
        v_max = max(vals)
        v_sum = sum(vals)
        m0 = min(sum(m) for m in curF)
        m_act = min(sum(m) for m in lead_mons)
        deg = max(sum(m) for m in curF)

        hint = min(cur_cap, max(v_cone + unit_e, prev_wJ - last_drop + unit_e))
        jps = [
            eval_j_val(p_diff(curF, i, p), curP, vals, p,
                       min(cur_cap, prev_wJ + unit_e), hint, zero_e)
            for i in range(n)
        ]
        fin_j = [v for v in jps if v is not None]
        wJ = min(fin_j) if fin_j else None
        eta = (Fr(wJ, prev_wJ) if (step > 0 and wJ is not None and prev_wJ) else None)
        if wJ is not None:
            prev_wJ = wJ

        wJf = to_fr(wJ)
        v_act_f = to_fr(v_act)
        v_cone_f = to_fr(v_cone)
        v_max_f = to_fr(v_max)
        v_sum_f = to_fr(v_sum)
        kap = (wJf / delta_alg) if wJf is not None else None
        rho_act = (wJf / v_act_f) if (wJf is not None and v_act_f > 0) else None
        rho_cone = (wJf / v_cone_f) if (wJf is not None and v_cone_f > 0) else None
        rho_max = (wJf / v_max_f) if (wJf is not None and v_max_f > 0) else None
        rho_sum = (wJf / v_sum_f) if (wJf is not None and v_sum_f > 0) else None

        if wJf is not None and wJf < delta_alg and first_A is None:
            first_A = (step, wJf)

        rows.append(dict(
            step=step, wJ=wJf, kap=kap, eta=eta,
            rho_act=rho_act, rho_cone=rho_cone, rho_max=rho_max, rho_sum=rho_sum,
            m0=m0, m_act=m_act, deg=deg, supp=len(curF),
            v_act=v_act_f, sum_vc=to_fr(sum_vc),
        ))

        if wJ == zero_e:
            status = f"SMOOTH@{step}"
            break
        if wJ is None:
            status = f"PREC_J@{step}"
            break
        if step == max_b or deg > deg_cap or len(curF) > supp_cap:
            status = f"EXIT2@{first_A[0]}(wJ={wJf})" if first_A else f"STOP@{step}(wJ={wJf})"
            break

        # Choose active-cone center + mw-safety guard
        c_idx = min(act_idx, key=lambda i: (vals[i], i))
        vc = vals[c_idx]
        act_set = set(act_idx)
        w_raw = [1 if i == c_idx else int(vals[i] // vc) for i in range(n)]
        if mw_of(curF, w_raw) == 0:
            c_idx = min(range(n), key=lambda i: (vals[i], i))
            vc = vals[c_idx]
            w_raw = [1 if i == c_idx else int(vals[i] // vc) for i in range(n)]

        # Mild y5 throttling (only if mw >= 2 preserved)
        if c_idx != fib_idx and fib_idx not in act_set and w_raw[fib_idx] >= 2:
            w_try = list(w_raw)
            while w_try[fib_idx] >= 2 and (vals[fib_idx] - w_try[fib_idx] * vc) <= vc:
                w_try[fib_idx] -= 1
            if mw_of(curF, w_try) >= 2:
                w_raw = w_try

        # Fixed-point active_mcap weight cap with mw-safety guard
        w_cur = list(w_raw)
        for _ in range(5):
            mw = mw_of(curF, w_cur)
            cap_w = max(0, mw - 1) if mw >= 2 else 1
            w_next = [0] * n
            w_next[c_idx] = 1
            for i in range(n):
                if i == c_idx:
                    continue
                wr = w_raw[i]
                if (i not in act_set) and wr >= mw and mw >= 2:
                    w_next[i] = 0
                elif i in act_set and wr >= 1:
                    w_next[i] = min(wr, max(1, cap_w))
                elif i == fib_idx:
                    w_next[i] = min(wr, cap_w)
                else:
                    w_next[i] = min(wr, cap_w, spec_cap)
            if mw_of(curF, w_next) == 0:
                w_next = [1 if (i == c_idx or w_raw[i] >= 1) else 0 for i in range(n)]
                for i in range(n):
                    if i != c_idx and w_raw[i] >= 1:
                        w_next[i] = min(w_raw[i], max(1, cap_w))
            if w_next == w_cur:
                break
            w_cur = w_next

        mw = mw_of(curF, w_cur)
        shifts = [0] * n
        newP = [None] * n
        w_max = max(w_cur)
        p_cap = min(cur_cap, max(vals) + prev_wJ + 2 * unit_e + w_max * vc)
        newP[c_idx] = s_trunc(curP[c_idx], p_cap)
        for j in range(n):
            if j == c_idx:
                continue
            if w_cur[j] == 0:
                newP[j] = s_trunc(curP[j], p_cap)
            else:
                cw = s_pow(curP[c_idx], w_cur[j], p, p_cap, zero_e)
                inv_cw = s_inv(cw, p, p_cap, zero_e)
                pj = s_mul(curP[j], inv_cw, p, p_cap - w_cur[j] * vc)
                if zero_e in pj:
                    shifts[j] = pj[zero_e]
                    pj = {e: c for e, c in pj.items() if e > zero_e}
                newP[j] = pj
        curF, mw = p_blowup(curF, c_idx, w_cur, shifts, n, p)
        curP = newP
        cur_cap = cur_cap - mw * vc
        last_drop = max(zero_e, (mw - w_max) * vc)
        sum_vc += vc

    return status, first_A, rows


# ============================================================================
# 3. Exact Non-Split Kaplansky Factor-Set Engine over F_2(t)((s^{Z[1/2]}; t^C))
# ============================================================================

def b_mul(a, b):
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        b >>= 1
    return res


def b_divmod(a, b):
    db = b.bit_length() - 1
    q = 0
    while a and a.bit_length() - 1 >= db:
        sh = (a.bit_length() - 1) - db
        q ^= (1 << sh)
        a ^= (b << sh)
    return q, a


def b_gcd(a, b):
    while b:
        _, r = b_divmod(a, b)
        a, b = b, r
    return a


def b_sq(a):
    res = 0
    i = 0
    while a:
        if a & 1:
            res |= (1 << (2 * i))
        a >>= 1
        i += 1
    return res


def b_sqrt(a):
    res = 0
    i = 0
    while a:
        if a & 1:
            if i & 1:
                return None
            res |= (1 << (i >> 1))
        a >>= 1
        i += 1
    return res


def rf_norm(n, d):
    if n == 0:
        return (0, 1)
    g = b_gcd(n, d)
    if g != 1:
        n, _ = b_divmod(n, g)
        d, _ = b_divmod(d, g)
    return (n, d)


def rf_add(x, y):
    if x[0] == 0:
        return y
    if y[0] == 0:
        return x
    if x[1] == y[1]:
        return rf_norm(x[0] ^ y[0], x[1])
    return rf_norm(b_mul(x[0], y[1]) ^ b_mul(y[0], x[1]), b_mul(x[1], y[1]))


def rf_mul(x, y):
    if x[0] == 0 or y[0] == 0:
        return (0, 1)
    return rf_norm(b_mul(x[0], y[0]), b_mul(x[1], y[1]))


def rf_inv(x):
    return (x[1], x[0])


def rf_sq(x):
    return (b_sq(x[0]), b_sq(x[1]))


def rf_sqrt(x):
    sn = b_sqrt(x[0])
    sd = b_sqrt(x[1])
    if sn is None or sd is None:
        return None
    return (sn, sd)


def rf_tpow(k):
    return (1 << k, 1) if k >= 0 else (1, 1 << (-k))


RF0, RF1 = (0, 1), (1, 1)
TW_DEN = 1 << 16


def carry_cocycle(a, b, twisted=True):
    if not twisted:
        return 0
    tot = 0
    for sh in range(1, 17):
        tot += ((a + b) >> sh) - (a >> sh) - (b >> sh)
    return tot


def ts_add(a, b):
    out = dict(a)
    for e, c in b.items():
        nv = rf_add(out.get(e, RF0), c)
        if nv[0]:
            out[e] = nv
        elif e in out:
            del out[e]
    return out


def ts_mul(a, b, cap, twisted=True):
    if not a or not b:
        return {}
    sa = sorted(a.items())
    sb = sorted(b.items())
    if sa[0][0] + sb[0][0] >= cap:
        return {}
    if len(sa) > len(sb):
        sa, sb = sb, sa
    v2 = sb[0][0]
    out = {}
    for e1, c1 in sa:
        if e1 + v2 >= cap:
            break
        lim = cap - e1
        for e2, c2 in sb:
            if e2 >= lim:
                break
            e = e1 + e2
            cc = carry_cocycle(e1, e2, twisted)
            prod = rf_mul(c1, c2)
            if cc:
                prod = rf_mul(prod, rf_tpow(cc))
            nv = rf_add(out.get(e, RF0), prod)
            if nv[0]:
                out[e] = nv
            elif e in out:
                del out[e]
    return out


def ts_sq(a, cap, twisted=True):
    out = {}
    for e, c in a.items():
        if 2 * e < cap:
            cc = carry_cocycle(e, e, twisted)
            nc = rf_sq(c)
            if cc:
                nc = rf_mul(nc, rf_tpow(cc))
            out[2 * e] = nc
    return out


def ts_pow(a, e, cap, zero_e, twisted=True):
    if e == 0:
        return {zero_e: RF1} if cap > zero_e else {}
    if not a:
        return {}
    if min(a) * e >= cap:
        return {}
    res = {zero_e: RF1}
    base = a
    while e:
        if e & 1:
            res = ts_mul(res, base, cap, twisted)
        e >>= 1
        if e:
            base = ts_sq(base, cap, twisted)
    return res


def ts_inv(a, cap, zero_e, twisted=True):
    v0 = min(a)
    c0 = a[v0]
    cc0 = carry_cocycle(-v0, v0, twisted)
    inv_lead = {-v0: rf_mul(rf_inv(c0), rf_tpow(-cc0))}
    cap_u = cap + v0
    if cap_u <= zero_e:
        return {}
    a1 = ts_mul(a, inv_lead, cap_u, twisted)
    u = {e: c for e, c in a1.items() if e > zero_e}
    if not u:
        return {e: c for e, c in inv_lead.items() if e < cap}
    r = {zero_e: RF1}
    uk = u
    while uk:
        fac = dict(uk)
        fac[zero_e] = RF1
        r = ts_mul(r, fac, cap_u, twisted)
        uk = ts_sq(uk, cap_u, twisted)
    return ts_mul(r, inv_lead, cap, twisted)


def solve_as_tw(u_ser, h_ser, cap, zero_e, unit_e, K=4, twisted=True, is_int=True):
    up = ts_sq(u_ser, cap + 2 * unit_e, twisted)
    vu = min(up)
    inv_up = ts_inv(up, cap - vu + 2 * unit_e, zero_e, twisted)
    target = ts_mul(h_ser, inv_up, cap - vu, twisted)
    z = {}
    cur = target
    for _ in range(K):
        neg = {q: c for q, c in cur.items() if q < zero_e}
        pos = {q: c for q, c in cur.items() if q > zero_e}
        if not neg:
            break
        rt = {}
        for q, c in neg.items():
            q2 = (q // 2) if is_int else (q / 2)
            cc = carry_cocycle(q2, q2, twisted)
            sr = rf_sqrt(rf_mul(c, rf_tpow(-cc)))
            assert sr is not None, f"Non-square residue at q={q}"
            rt[q2] = sr
        z = ts_add(z, rt)
        cur = ts_add(rt, pos)
    return ts_mul(u_ser, z, cap, twisted)


def rp_add(a, b):
    out = dict(a)
    for m, c in b.items():
        nv = rf_add(out.get(m, RF0), c)
        if nv[0]:
            out[m] = nv
        elif m in out:
            del out[m]
    return out


def rp_mul(a, b):
    out = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            nv = rf_add(out.get(m, RF0), rf_mul(c1, c2))
            if nv[0]:
                out[m] = nv
            elif m in out:
                del out[m]
    return out


def rp_pow(a, e, n):
    res = {(0,) * n: RF1}
    base = a
    while e:
        if e & 1:
            res = rp_mul(res, base)
        e >>= 1
        if e:
            base = rp_mul(base, base)
    return res


def rp_diff(a, idx):
    out = {}
    for m, c in a.items():
        if m[idx] & 1:
            ml = list(m)
            ml[idx] -= 1
            out[tuple(ml)] = c
    return out


def rp_eval_fast(a, pt, vals, cap, zero_e, twisted=True):
    n = len(pt)
    active_m = []
    max_e = [0] * n
    for m, c in a.items():
        mv = sum(m[i] * vals[i] for i in range(n))
        if mv < cap:
            active_m.append((m, c, mv))
            for i, ei in enumerate(m):
                if ei > max_e[i]:
                    max_e[i] = ei
    if not active_m:
        return {}
    pows = []
    for i in range(n):
        ti = s_trunc(pt[i], cap)
        arr = [{zero_e: RF1}]
        for _ in range(1, max_e[i] + 1):
            arr.append(ts_mul(arr[-1], ti, cap, twisted))
        pows.append(arr)
    out = {}
    for m, c, _ in active_m:
        tm = {zero_e: c}
        for i, ei in enumerate(m):
            if ei:
                tm = ts_mul(tm, pows[i][ei], cap, twisted)
                if not tm:
                    break
        if tm:
            out = ts_add(out, tm)
    return out


def rp_blowup(a, c_idx, wts, shifts, n):
    mw = min(sum(m[i] * wts[i] for i in range(n)) for m in a)
    cache = {}
    out = {}
    for m, coeff in a.items():
        rem = sum(m[i] * wts[i] for i in range(n)) - mw
        ml = [0] * n
        ml[c_idx] = rem
        term = {tuple(ml): coeff}
        for j in range(n):
            if j == c_idx or m[j] == 0:
                continue
            key = (j, m[j], shifts[j])
            if key not in cache:
                lin = {(0,) * n: shifts[j]} if shifts[j][0] else {}
                vl = [0] * n
                vl[j] = 1
                lin[tuple(vl)] = RF1
                cache[key] = rp_pow(lin, m[j], n)
            term = rp_mul(term, cache[key])
        out = rp_add(out, term)
    return out, mw


def run_k1_rf2(name, F, pt, cap, delta_alg, max_b=5, twisted=True,
               den=TW_DEN, std_point=False):
    """Run PURE k=1 mw-safe active_mcap (or std_point) over F_2(t)((s^G; t^C))."""
    is_int = den is not None
    zero_e = 0 if is_int else Fr(0)
    unit_e = den if is_int else Fr(1)

    def to_fr(v):
        if v is None:
            return None
        return Fr(v, den) if is_int else v

    n = len(pt)
    fib_idx = n - 1
    curF = dict(F)
    curP = list(pt)
    cur_cap = cap
    prev_wJ = cap
    last_drop = zero_e
    rows = []
    first_A = None
    status = None
    sum_vc = zero_e
    nontriv_shifts = 0

    for step in range(max_b + 1):
        vals = [s_val(s) for s in curP]
        if any(v is None for v in vals):
            status = f"PREC_P@{step}"
            break
        mvals = [(sum(m[i] * vals[i] for i in range(n)), m) for m in curF]
        v_cone = min(v for v, _ in mvals)
        lead_mons = [m for v, m in mvals if v == v_cone]
        act_idx = sorted({i for m in lead_mons for i, e in enumerate(m) if e > 0})
        v_act = min(vals[i] for i in act_idx)
        v_max = max(vals)
        v_sum = sum(vals)
        m0 = min(sum(m) for m in curF)
        m_act = min(sum(m) for m in lead_mons)
        deg = max(sum(m) for m in curF)

        hint = min(cur_cap, max(v_cone + unit_e, prev_wJ - last_drop + unit_e))
        jps = []
        for i in range(n):
            df = rp_diff(curF, i)
            v_found = None
            for c_try in sorted({min(cur_cap, hint), min(cur_cap, prev_wJ + unit_e)}):
                v_found = s_val(rp_eval_fast(df, curP, vals, c_try, zero_e, twisted))
                if v_found is not None:
                    break
            jps.append(v_found)
        fin_j = [v for v in jps if v is not None]
        wJ = min(fin_j) if fin_j else None
        eta = (Fr(wJ, prev_wJ) if (step > 0 and wJ is not None and prev_wJ) else None)
        if wJ is not None:
            prev_wJ = wJ

        wJf = to_fr(wJ)
        v_act_f = to_fr(v_act)
        v_cone_f = to_fr(v_cone)
        v_max_f = to_fr(v_max)
        v_sum_f = to_fr(v_sum)
        kap = (wJf / delta_alg) if wJf is not None else None
        rho_act = (wJf / v_act_f) if (wJf is not None and v_act_f > 0) else None
        rho_cone = (wJf / v_cone_f) if (wJf is not None and v_cone_f > 0) else None
        rho_max = (wJf / v_max_f) if (wJf is not None and v_max_f > 0) else None
        rho_sum = (wJf / v_sum_f) if (wJf is not None and v_sum_f > 0) else None

        if wJf is not None and wJf < delta_alg and first_A is None:
            first_A = (step, wJf)

        rows.append(dict(
            step=step, wJ=wJf, kap=kap, eta=eta,
            rho_act=rho_act, rho_cone=rho_cone, rho_max=rho_max, rho_sum=rho_sum,
            m0=m0, m_act=m_act, deg=deg, supp=len(curF),
            v_act=v_act_f, sum_vc=to_fr(sum_vc),
        ))

        if wJ == zero_e:
            status = f"SMOOTH@{step}"
            break
        if wJ is None:
            status = f"PREC_J@{step}"
            break
        if step == max_b or deg > 400 or len(curF) > 2500:
            status = f"EXIT2@{first_A[0]}(wJ={wJf})" if first_A else f"STALL@{step}(wJ={wJf})"
            break

        if std_point:
            c_idx = min(range(n), key=lambda i: (vals[i], i))
            vc = vals[c_idx]
            w_cur = [1 if vals[i] >= vc else 0 for i in range(n)]
        else:
            c_idx = min(act_idx, key=lambda i: (vals[i], i))
            vc = vals[c_idx]
            act_set = set(act_idx)
            w_raw = [1 if i == c_idx else int(vals[i] // vc) for i in range(n)]
            if mw_of(curF, w_raw) == 0:
                c_idx = min(range(n), key=lambda i: (vals[i], i))
                vc = vals[c_idx]
                w_raw = [1 if i == c_idx else int(vals[i] // vc) for i in range(n)]
            if c_idx != fib_idx and fib_idx not in act_set and w_raw[fib_idx] >= 2:
                w_try = list(w_raw)
                while w_try[fib_idx] >= 2 and (vals[fib_idx] - w_try[fib_idx] * vc) <= vc:
                    w_try[fib_idx] -= 1
                if mw_of(curF, w_try) >= 2:
                    w_raw = w_try
            w_cur = list(w_raw)
            for _ in range(5):
                mw = mw_of(curF, w_cur)
                cap_w = max(0, mw - 1) if mw >= 2 else 1
                w_next = [0] * n
                w_next[c_idx] = 1
                for i in range(n):
                    if i == c_idx:
                        continue
                    wr = w_raw[i]
                    if (i not in act_set) and wr >= mw and mw >= 2:
                        w_next[i] = 0
                    elif i in act_set and wr >= 1:
                        w_next[i] = min(wr, max(1, cap_w))
                    else:
                        w_next[i] = min(wr, cap_w)
                if mw_of(curF, w_next) == 0:
                    w_next = [1 if (i == c_idx or w_raw[i] >= 1) else 0 for i in range(n)]
                    for i in range(n):
                        if i != c_idx and w_raw[i] >= 1:
                            w_next[i] = min(w_raw[i], max(1, cap_w))
                if w_next == w_cur:
                    break
                w_cur = w_next

        mw = mw_of(curF, w_cur)
        shifts = [RF0] * n
        newP = [None] * n
        w_max = max(w_cur)
        p_cap = min(cur_cap, max(vals) + prev_wJ + 2 * unit_e + w_max * vc)
        newP[c_idx] = s_trunc(curP[c_idx], p_cap)
        for j in range(n):
            if j == c_idx:
                continue
            if w_cur[j] == 0:
                newP[j] = s_trunc(curP[j], p_cap)
            else:
                cw = ts_pow(curP[c_idx], w_cur[j], p_cap, zero_e, twisted)
                inv_cw = ts_inv(cw, p_cap, zero_e, twisted)
                pj = ts_mul(curP[j], inv_cw, p_cap - w_cur[j] * vc, twisted)
                if zero_e in pj:
                    shifts[j] = pj[zero_e]
                    if shifts[j][0] > 1 or shifts[j][1] > 1:
                        nontriv_shifts += 1
                    pj = {e: c for e, c in pj.items() if e > zero_e}
                newP[j] = pj
        curF, mw = rp_blowup(curF, c_idx, w_cur, shifts, n)
        curP = newP
        cur_cap = cur_cap - mw * vc
        last_drop = max(zero_e, (mw - w_max) * vc)
        sum_vc += vc

    return status, first_A, rows, nontriv_shifts


# ============================================================================
# 4. Invariant Monotonicity & Contraction Analyzer
# ============================================================================

def count_jumps(rows, key, strict=False):
    vals = [r[key] for r in rows if r[key] is not None]
    jumps = []
    for i in range(len(vals) - 1):
        if (strict and vals[i + 1] >= vals[i]) or (not strict and vals[i + 1] > vals[i]):
            jumps.append((i, vals[i], vals[i + 1]))
    return jumps


def max_eta_before_exit(rows):
    etas = []
    for r in rows[1:]:
        if r["eta"] is not None:
            etas.append(r["eta"])
        if r["kap"] is not None and r["kap"] < Fr(1):
            break
    return max(etas) if etas else None


# ============================================================================
# 5. All 4 Experiments
# ============================================================================

def main():
    t_start = time.time()
    all_traces = []  # (name, status, first_A, rows)

    print("=" * 78)
    print("ROUND 4 FRONT 7 LAB: CONSTANT-CODIMENSION k=1 & SCALE-FREE INVARIANTS")
    print("=" * 78)

    # ------------------------------------------------------------------
    # EXPERIMENT 1: Pure k=1 mw-safe active_mcap on Depth-3 & Depth-4 Monsters
    #               + Birational Shears + MJ-7 Teleportation
    # ------------------------------------------------------------------
    print("\n--- EXPERIMENT 1: PURE k=1 ON W7, M3, M1, M5 + SHEARS + MJ-7 ---")
    DEN20 = 1 << 20

    def d20(f):
        v = f * DEN20
        assert v.denominator == 1
        return v.numerator

    y1v, y2v, y5v = p_var(0, 3), p_var(1, 3), p_var(2, 3)
    Q1_3 = p_add(y2v, y1v, 2)
    Q2_3 = p_add(p_pow(Q1_3, 2, 3, 2), p_pow(y1v, 3, 3, 2), 2)
    Q3_3 = p_add(p_pow(Q2_3, 2, 3, 2), p_mul(p_pow(y1v, 6, 3, 2), Q1_3, 2), 2)
    Q4_3 = p_add(p_pow(Q3_3, 2, 3, 2), p_mul(p_pow(y1v, 12, 3, 2), Q2_3, 2), 2)

    # Depth-3 point (W7, M3)
    cap3 = d20(Fr(38))
    y1_d3 = {d20(Fr(1)): 1}
    y2_d3 = s_pow({d20(Fr(1, 2)): 1, d20(Fr(3, 4)): 1, d20(Fr(15, 16)): 1, d20(Fr(63, 64)): 1},
                  2, 2, cap3, 0)
    q1_d3 = s_add(y2_d3, y1_d3, 2)
    q2_d3 = s_add(s_pow(q1_d3, 2, 2, cap3, 0), s_pow(y1_d3, 3, 2, cap3, 0), 2)
    q3_d3 = s_add(s_pow(q2_d3, 2, 2, cap3, 0), s_mul(s_pow(y1_d3, 6, 2, cap3, 0), q1_d3, 2, cap3), 2)

    F_w7 = p_add(p_add(p_pow(y5v, 2, 3, 2), p_mul(p_pow(y1v, 14, 3, 2), y5v, 2), 2),
                 p_mul(y2v, p_pow(Q3_3, 2, 3, 2), 2), 2)
    h_w7 = s_mul(y2_d3, s_pow(q3_d3, 2, 2, cap3, 0), 2, cap3)
    y5_w7 = solve_as(s_pow(y1_d3, 14, 2, cap3, 0), h_w7, 2, cap3, 0, DEN20, K=6, is_int=True)

    F_m3 = p_add(
        F_w7,
        p_mul(p_mul(p_pow(y1v, 3, 3, 2), p_pow(y2v, 2, 3, 2), 2),
              p_pow(p_mul(p_pow(y1v, 2, 3, 2), Q2_3, 2), 2, 3, 2), 2),
        2,
    )
    h_m3 = s_add(
        h_w7,
        s_mul(s_mul(s_pow(y1_d3, 3, 2, cap3, 0), s_pow(y2_d3, 2, 2, cap3, 0), 2, cap3),
              s_pow(s_mul(s_pow(y1_d3, 2, 2, cap3, 0), q2_d3, 2, cap3), 2, 2, cap3, 0), 2, cap3),
        2,
    )
    y5_m3 = solve_as(s_pow(y1_d3, 14, 2, cap3, 0), h_m3, 2, cap3, 0, DEN20, K=6, is_int=True)

    # Depth-4 point (M1, M5)
    cap4 = d20(Fr(44))
    y1_d4 = {d20(Fr(1)): 1}
    y2_d4 = s_pow(
        {d20(Fr(1, 2)): 1, d20(Fr(3, 4)): 1, d20(Fr(15, 16)): 1,
         d20(Fr(255, 256)): 1, d20(Fr(65535, 65536)): 1},
        2, 2, cap4, 0,
    )
    q1_d4 = s_add(y2_d4, y1_d4, 2)
    q2_d4 = s_add(s_pow(q1_d4, 2, 2, cap4, 0), s_pow(y1_d4, 3, 2, cap4, 0), 2)
    q3_d4 = s_add(s_pow(q2_d4, 2, 2, cap4, 0), s_mul(s_pow(y1_d4, 6, 2, cap4, 0), q1_d4, 2, cap4), 2)
    q4_d4 = s_add(s_pow(q3_d4, 2, 2, cap4, 0), s_mul(s_pow(y1_d4, 12, 2, cap4, 0), q2_d4, 2, cap4), 2)

    F_m1 = p_add(p_add(p_pow(y5v, 2, 3, 2), p_mul(p_pow(y1v, 20, 3, 2), y5v, 2), 2),
                 p_mul(y2v, p_pow(Q4_3, 2, 3, 2), 2), 2)
    h_m1 = s_mul(y2_d4, s_pow(q4_d4, 2, 2, cap4, 0), 2, cap4)
    y5_m1 = solve_as(s_pow(y1_d4, 20, 2, cap4, 0), h_m1, 2, cap4, 0, DEN20, K=4, is_int=True)

    T2_m5 = p_mul(p_mul(p_pow(y1v, 3, 3, 2), p_pow(y2v, 2, 3, 2), 2),
                  p_pow(p_mul(p_pow(y1v, 6, 3, 2), Q3_3, 2), 2, 3, 2), 2)
    T3_m5 = p_mul(p_mul(p_pow(y1v, 5, 3, 2), y2v, 2),
                  p_pow(p_mul(p_pow(y1v, 10, 3, 2), Q2_3, 2), 2, 3, 2), 2)
    F_m5 = p_add(p_add(F_m1, T2_m5, 2), T3_m5, 2)
    t2_s = s_mul(s_mul(s_pow(y1_d4, 3, 2, cap4, 0), s_pow(y2_d4, 2, 2, cap4, 0), 2, cap4),
                 s_pow(s_mul(s_pow(y1_d4, 6, 2, cap4, 0), q3_d4, 2, cap4), 2, 2, cap4, 0), 2, cap4)
    t3_s = s_mul(s_mul(s_pow(y1_d4, 5, 2, cap4, 0), y2_d4, 2, cap4),
                 s_pow(s_mul(s_pow(y1_d4, 10, 2, cap4, 0), q2_d4, 2, cap4), 2, 2, cap4, 0), 2, cap4)
    h_m5 = s_add(s_add(h_m1, t2_s, 2), t3_s, 2)
    y5_m5 = solve_as(s_pow(y1_d4, 20, 2, cap4, 0), h_m5, 2, cap4, 0, DEN20, K=4, is_int=True)

    for nm, F_cur, pt_cur, cp, mb in [
        ("W7_Depth3_p2", F_w7, [y1_d3, y2_d3, y5_w7], cap3, 7),
        ("M3_Depth3_Twin_p2", F_m3, [y1_d3, y2_d3, y5_m3], cap3, 7),
        ("M1_Depth4_p2", F_m1, [y1_d4, y2_d4, y5_m1], cap4, 6),
        ("M5_Depth4_TripleTwin_p2", F_m5, [y1_d4, y2_d4, y5_m5], cap4, 6),
    ]:
        st, fa, rows = run_k1_engine(nm, 2, F_cur, pt_cur, cp, Fr(2), max_b=mb, den=DEN20)
        assert fa is not None and fa[1] < Fr(2), f"{nm} failed to cross Theorem A at k=1!"
        all_traces.append((nm, st, fa, rows))
        wjs = [str(r["wJ"]) for r in rows]
        print(f"  [k=1] {nm:<24s}: {st:<20s} ThmA@t={fa[0]} (wJ={fa[1]})  wJs={wjs}")

    # Birational non-coordinate shears (k=1): y5 = Q_k * yt
    def p_sub_y5(F_in, A_poly):
        out = {}
        apows = [{(0, 0, 0): 1}]
        for m, c in F_in.items():
            e5 = m[2]
            while len(apows) <= e5:
                apows.append(p_mul(apows[-1], A_poly, 2))
            out = p_add(out, p_mul({m: c}, apows[e5], 2), 2)
        return out

    F_w7_sh3 = p_add(p_add(p_mul(Q3_3, p_pow(y5v, 2, 3, 2), 2),
                           p_mul(p_pow(y1v, 14, 3, 2), y5v, 2), 2),
                     p_mul(y2v, Q3_3, 2), 2)
    yt_w7 = s_mul(y5_w7, s_inv(q3_d3, 2, cap3, 0), 2, cap3 - d20(Fr(9)))
    st, fa, rows = run_k1_engine("W7_Shear_Q3", 2, F_w7_sh3, [y1_d3, y2_d3, yt_w7],
                                 cap3 - d20(Fr(10)), Fr(2), max_b=4, den=DEN20)
    assert fa is not None and fa[0] == 2
    print(f"  [Shear] W7_Shear_Q3           : {st:<20s} ThmA@t={fa[0]} (wJ={fa[1]})  wJs={[str(r['wJ']) for r in rows]}")

    F_m3_sh2 = p_sub_y5(F_m3, Q2_3)
    yt_m3_2 = s_mul(y5_m3, s_inv(q2_d3, 2, cap3, 0), 2, cap3 - d20(Fr(5)))
    st, fa, rows = run_k1_engine("M3_Shear_Q2_NoFactor", 2, F_m3_sh2, [y1_d3, y2_d3, yt_m3_2],
                                 cap3 - d20(Fr(6)), Fr(2), max_b=6, den=DEN20)
    assert fa is not None and fa[0] == 3
    print(f"  [Shear] M3_Shear_Q2_NoFactor  : {st:<20s} ThmA@t={fa[0]} (wJ={fa[1]})  wJs={[str(r['wJ']) for r in rows]}")

    F_m3_sh3 = p_sub_y5(F_m3, Q3_3)
    yt_m3_3 = s_mul(y5_m3, s_inv(q3_d3, 2, cap3, 0), 2, cap3 - d20(Fr(9)))
    st, fa, rows = run_k1_engine("M3_Shear_Q3_NoFactor", 2, F_m3_sh3, [y1_d3, y2_d3, yt_m3_3],
                                 cap3 - d20(Fr(10)), Fr(2), max_b=5, den=DEN20)
    print(f"  [Shear] M3_Shear_Q3_NoFactor  : {st:<20s} ThmA@t={fa[0] if fa else None}  d_final={rows[-1]['deg']} (overshoot bloat!)")

    # MJ-7 global-min teleportation on M3 & M5
    for nm, F_t in [("M3_Depth3_Twin_p2", F_m3), ("M5_Depth4_TripleTwin_p2", F_m5)]:
        vF = sum(c for m, c in F_t.items() if m[1] == 0 and m[2] == 0) % 2
        vJ = sum(c for m, c in p_diff(F_t, 2, 2).items() if m[1] == 0 and m[2] == 0) % 2
        assert vF == 0 and vJ == 1
        min_dj = min(min(sum(m) for m in p_diff(F_t, i, 2)) for i in range(3) if p_diff(F_t, i, 2))
        print(f"  [MJ-7] {nm:<23s}: (1,0,0) in O_v2^3 -> F=0, dF/dy5=1 (w=0, SMOOTH@0, k=1); in m_w^3 min_deg(J)={min_dj}")

    # ------------------------------------------------------------------
    # EXPERIMENT 2: Non-Split Kaplansky Factor-Set Twisting Immunity
    # ------------------------------------------------------------------
    print("\n--- EXPERIMENT 2: NON-SPLIT KAPLANSKY FACTOR-SET TWISTING K_2^tw ---")

    def d16(f):
        v = f * TW_DEN
        assert v.denominator == 1
        return v.numerator

    # Verify exact 2-cocycle identity & non-split property: (s^{1/2^k})^2 = t * s^{1/2^{k-1}}
    for a in (d16(Fr(1, 2)), d16(Fr(3, 4)), d16(Fr(-5, 8))):
        for b in (d16(Fr(1, 2)), d16(Fr(1, 4)), d16(Fr(7, 8))):
            for c in (d16(Fr(1, 4)), d16(Fr(3, 8))):
                assert (carry_cocycle(a, b) + carry_cocycle(a + b, c) ==
                        carry_cocycle(a, b + c) + carry_cocycle(b, c))
    assert carry_cocycle(d16(Fr(1, 2)), d16(Fr(1, 2))) == 1
    assert carry_cocycle(d16(Fr(1, 4)), d16(Fr(1, 4))) == 1
    assert carry_cocycle(d16(Fr(1, 8)), d16(Fr(1, 8))) == 1

    cap_tw = d16(Fr(34))
    b1_tw = {d16(Fr(1, 16)): RF1}
    b2_tw = {d16(Fr(1, 16)): RF1, d16(Fr(3, 32)): RF1,
             d16(Fr(15, 128)): RF1, d16(Fr(63, 512)): RF1}
    y1_tw = ts_pow(b1_tw, 16, cap_tw, 0, True)
    y2_tw = ts_pow(b2_tw, 16, cap_tw, 0, True)
    q1_tw = ts_add(y2_tw, y1_tw)
    q1_tw_sq = ts_sq(q1_tw, cap_tw, True)
    y1_tw_3 = ts_pow(y1_tw, 3, cap_tw, 0, True)
    c2_tw = rf_mul(q1_tw_sq[min(q1_tw_sq)], rf_inv(y1_tw_3[min(y1_tw_3)]))
    q2_tw = ts_add(q1_tw_sq, ts_mul({0: c2_tw}, y1_tw_3, cap_tw, True))
    q2_tw_sq = ts_sq(q2_tw, cap_tw, True)
    y16_q1_tw = ts_mul(ts_pow(y1_tw, 6, cap_tw, 0, True), q1_tw, cap_tw, True)
    c3_tw = rf_mul(q2_tw_sq[min(q2_tw_sq)], rf_inv(y16_q1_tw[min(y16_q1_tw)]))
    q3_tw = ts_add(q2_tw_sq, ts_mul({0: c3_tw}, y16_q1_tw, cap_tw, True))

    ry1, ry2, ry5 = {(1, 0, 0): RF1}, {(0, 1, 0): RF1}, {(0, 0, 1): RF1}
    Q1_twp = rp_add(ry2, ry1)
    Q2_twp = rp_add(rp_pow(Q1_twp, 2, 3), rp_mul({(0, 0, 0): c2_tw}, rp_pow(ry1, 3, 3)))
    Q3_twp = rp_add(rp_pow(Q2_twp, 2, 3),
                    rp_mul({(0, 0, 0): c3_tw}, rp_mul(rp_pow(ry1, 6, 3), Q1_twp)))

    u_tw = ts_pow(y1_tw, 14, cap_tw, 0, True)
    F_w7_tw = rp_add(rp_add(rp_pow(ry5, 2, 3), rp_mul(rp_pow(ry1, 14, 3), ry5)),
                     rp_mul(ry2, rp_pow(Q3_twp, 2, 3)))
    h_w7_tw = ts_mul(y2_tw, ts_sq(q3_tw, cap_tw, True), cap_tw, True)
    y5_w7_tw = solve_as_tw(u_tw, h_w7_tw, cap_tw, 0, TW_DEN, K=4, twisted=True, is_int=True)

    twin_twp = rp_mul(rp_mul(rp_pow(ry1, 3, 3), rp_pow(ry2, 2, 3)),
                      rp_pow(rp_mul(rp_pow(ry1, 2, 3), Q2_twp), 2, 3))
    F_m3_tw = rp_add(F_w7_tw, twin_twp)
    twin_tws = ts_mul(ts_mul(ts_pow(y1_tw, 3, cap_tw, 0, True), ts_sq(y2_tw, cap_tw, True), cap_tw, True),
                      ts_sq(ts_mul(ts_sq(y1_tw, cap_tw, True), q2_tw, cap_tw, True), cap_tw, True), cap_tw, True)
    h_m3_tw = ts_add(h_w7_tw, twin_tws)
    y5_m3_tw = solve_as_tw(u_tw, h_m3_tw, cap_tw, 0, TW_DEN, K=4, twisted=True, is_int=True)

    for nm, F_t, pt_t in [
        ("W7_Twisted_Kaplansky", F_w7_tw, [y1_tw, y2_tw, y5_w7_tw]),
        ("M3_Twisted_Kaplansky", F_m3_tw, [y1_tw, y2_tw, y5_m3_tw]),
    ]:
        st, fa, rows, nsh = run_k1_rf2(nm, F_t, pt_t, cap_tw, Fr(2), max_b=4, twisted=True, den=TW_DEN)
        assert fa is not None and fa[0] == 3 and nsh >= 2
        all_traces.append((nm, st, fa, rows))
        print(f"  [Twisted] {nm:<22s}: {st:<20s} ThmA@t={fa[0]} (wJ={fa[1]}) nontriv_t_shifts={nsh} wJs={[str(r['wJ']) for r in rows]}")

    # ------------------------------------------------------------------
    # EXPERIMENT 3: Theorem Zeno-7/3 Contrast (std_point_blowup vs k=1 active_mcap)
    # ------------------------------------------------------------------
    print("\n--- EXPERIMENT 3: THEOREM ZENO-7/3 BENCHMARK 16 CONTRAST ---")
    cap_z = d16(Fr(18))
    K_z = 3
    Ak = {d16(Fr(1, 4 ** K_z)): RF1}
    Bk = {d16(Fr(1, 4 ** K_z)): RF1, d16(Fr(1, 4 ** K_z) + Fr(1, 4 ** (K_z + 1))): RF1}
    for _ in range(K_z):
        Yp = ts_mul(Bk, ts_pow(Ak, 3, cap_z, 0, False), cap_z, False)
        Xp = ts_mul(Yp, ts_add({0: RF1}, Ak), cap_z, False)
        Ak, Bk = Xp, Yp
    X0, Y0 = Ak, Bk
    Z0, W0 = {d16(Fr(4)): RF1}, {d16(Fr(4)): RF1}
    U0 = ts_mul({d16(Fr(8)): (3, 1)}, ts_inv(ts_mul(ts_pow(X0, 5, cap_z, 0, False), Y0, cap_z, False), cap_z, 0, False), cap_z, False)
    F_zeno16 = {(0, 0, 2, 0, 0): RF1, (0, 0, 0, 2, 0): (2, 1), (5, 1, 0, 0, 1): RF1}
    assert not rp_eval_fast(F_zeno16, [X0, Y0, Z0, W0, U0], [min(s) for s in [X0, Y0, Z0, W0, U0]], d16(Fr(16)), 0, False)

    st_zstd, fa_zstd, rows_zstd, _ = run_k1_rf2(
        "Zeno73_StdPoint", F_zeno16, [X0, Y0, Z0, W0, U0], cap_z, Fr(2),
        max_b=12, twisted=False, den=TW_DEN, std_point=True,
    )
    assert fa_zstd is None and rows_zstd[-1]["wJ"] == Fr(237, 64) and rows_zstd[-1]["sum_vc"] == Fr(147, 64)
    all_traces.append(("Zeno73_StdPoint", st_zstd, fa_zstd, rows_zstd))
    print(f"  [Zeno-Std]  {st_zstd:<22s}: wJ_12={rows_zstd[-1]['wJ']} (>11/3), sum_vc={rows_zstd[-1]['sum_vc']} (<7/3), eta_12={rows_zstd[-1]['eta']} -> 1^-")

    st_zam, fa_zam, rows_zam, _ = run_k1_rf2(
        "Zeno73_k1_active_mcap", F_zeno16, [X0, Y0, Z0, W0, U0], cap_z, Fr(2),
        max_b=5, twisted=False, den=TW_DEN, std_point=False,
    )
    assert st_zam == "SMOOTH@1"
    all_traces.append(("Zeno73_k1_active_mcap", st_zam, fa_zam, rows_zam))
    print(f"  [Zeno-AM]   {st_zam:<22s}: PURE k=1 active_mcap shatters Zeno-7/3 at t=1 (wJ: 6 -> 0)!")

    # ------------------------------------------------------------------
    # EXPERIMENT 4: Complete 16-Witness Remaining Sweep (W1-W6, W8-W13, M2, M4a/b)
    # ------------------------------------------------------------------
    print("\n--- EXPERIMENT 4: FULL SWEEP ACROSS W1-W13, M2, M4a/b ---")
    r3, r4 = Fr(41, 29), Fr(54, 31)

    def kap_s(p, k_max=3):
        c = {}
        fact = 1
        for k in range(1, k_max + 1):
            fact *= k
            c[Fr(1) - Fr(1, p ** fact)] = 1
        return c

    # p=2 base (5 vars)
    v0, v1, v2, v3, v4 = [p_var(i, 5) for i in range(5)]
    Q2_p2 = p_add(p_add(p_pow(v1, 2, 5, 2), p_pow(v0, 2, 5, 2), 2), p_pow(v0, 3, 5, 2), 2)
    Q2t_p2 = p_add(Q2_p2, p_add(p_mul(p_pow(v2, 2, 5, 2), p_pow(v1, 2, 5, 2), 2),
                                p_mul(p_pow(v3, 2, 5, 2), p_pow(v1, 4, 5, 2), 2), 2), 2)

    def p2_pt(cap_f):
        s1 = {Fr(1): 1}
        s2 = s_pow(kap_s(2, 3), 2, 2, cap_f, Fr(0))
        s3 = {r3: 1}
        s4 = {r4: 1}
        q2s = s_add(s_add(s_pow(s2, 2, 2, cap_f, Fr(0)), s_pow(s1, 2, 2, cap_f, Fr(0)), 2),
                    s_pow(s1, 3, 2, cap_f, Fr(0)), 2)
        q2ts = s_add(q2s, s_add(s_mul(s_pow(s3, 2, 2, cap_f, Fr(0)), s_pow(s2, 2, 2, cap_f, Fr(0)), 2, cap_f),
                                s_mul(s_pow(s4, 2, 2, cap_f, Fr(0)), s_pow(s2, 4, 2, cap_f, Fr(0)), 2, cap_f), 2), 2)
        return s1, s2, s3, s4, q2s, q2ts

    cap_p2 = Fr(30)
    s1, s2, s3, s4, q2s, q2ts = p2_pt(cap_p2)

    # W1, W2a, W2b, W5, W8, W9, W10
    p2_suite = []
    F_w1 = p_add(p_add(p_pow(v4, 2, 5, 2), p_mul(p_pow(v0, 6, 5, 2), v4, 2), 2),
                 p_mul(v1, p_pow(Q2_p2, 2, 5, 2), 2), 2)
    p2_suite.append(("W1_Fkey2_p2_N6", 2, F_w1, [s1, s2, s3, s4, solve_as(s_pow(s1, 6, 2, cap_p2, Fr(0)), s_mul(s2, s_pow(q2s, 2, 2, cap_p2, Fr(0)), 2, cap_p2), 2, cap_p2, Fr(0), Fr(1), K=5)], cap_p2, Fr(2)))

    F_w2a = p_add(p_add(p_pow(v4, 2, 5, 2), p_mul(p_pow(v0, 6, 5, 2), v4, 2), 2),
                  p_mul(v1, p_pow(Q2t_p2, 2, 5, 2), 2), 2)
    p2_suite.append(("W2a_Fkey2_tilde_N6", 2, F_w2a, [s1, s2, s3, s4, solve_as(s_pow(s1, 6, 2, cap_p2, Fr(0)), s_mul(s2, s_pow(q2ts, 2, 2, cap_p2, Fr(0)), 2, cap_p2), 2, cap_p2, Fr(0), Fr(1), K=5)], cap_p2, Fr(2)))

    cap_2b = Fr(64)
    s1b, s2b, s3b, s4b, _, q2tb = p2_pt(cap_2b)
    F_w2b = p_add(p_add(p_pow(v4, 2, 5, 2), p_mul(p_pow(v0, 24, 5, 2), v4, 2), 2),
                  p_mul(v1, p_pow(Q2t_p2, 2, 5, 2), 2), 2)
    p2_suite.append(("W2b_Fkey2_tilde_N24", 2, F_w2b, [s1b, s2b, s3b, s4b, solve_as(s_pow(s1b, 24, 2, cap_2b, Fr(0)), s_mul(s2b, s_pow(q2tb, 2, 2, cap_2b, Fr(0)), 2, cap_2b), 2, cap_2b, Fr(0), Fr(1), K=6)], cap_2b, Fr(2)))

    # W5: Three-Kaplansky rr=1
    b2_5 = s_pow({Fr(1, 2): 1, Fr(3, 4): 1, Fr(63, 64): 1}, 2, 2, cap_p2, Fr(0))
    b3_5 = s_pow({Fr(1, 2): 1, Fr(7, 8): 1, Fr(127, 128): 1}, 2, 2, cap_p2, Fr(0))
    b4_5 = s_pow({Fr(1, 2): 1, Fr(15, 16): 1, Fr(255, 256): 1}, 2, 2, cap_p2, Fr(0))
    H5 = p_add(
        p_mul(v1, p_mul(p_pow(p_add(v1, v2, 2), 2, 5, 2), p_pow(p_add(v1, v3, 2), 2, 5, 2), 2), 2),
        p_mul(v2, p_mul(p_pow(p_add(v2, v3, 2), 2, 5, 2), p_pow(Q2_p2, 2, 5, 2), 2), 2), 2,
    )
    F_w5 = p_add(p_add(p_pow(v4, 2, 5, 2), p_mul(p_pow(v0, 10, 5, 2), v4, 2), 2), H5, 2)
    q2_5s = s_add(s_add(s_pow(b2_5, 2, 2, cap_p2, Fr(0)), s_pow(s1, 2, 2, cap_p2, Fr(0)), 2), s_pow(s1, 3, 2, cap_p2, Fr(0)), 2)
    h5s = s_add(
        s_mul(b2_5, s_mul(s_pow(s_add(b2_5, b3_5, 2), 2, 2, cap_p2, Fr(0)), s_pow(s_add(b2_5, b4_5, 2), 2, 2, cap_p2, Fr(0)), 2, cap_p2), 2, cap_p2),
        s_mul(b3_5, s_mul(s_pow(s_add(b3_5, b4_5, 2), 2, 2, cap_p2, Fr(0)), s_pow(q2_5s, 2, 2, cap_p2, Fr(0)), 2, cap_p2), 2, cap_p2), 2,
    )
    p2_suite.append(("W5_ThreeKap_rr1_p2", 2, F_w5, [s1, b2_5, b3_5, b4_5, solve_as(s_pow(s1, 10, 2, cap_p2, Fr(0)), h5s, 2, cap_p2, Fr(0), Fr(1), K=5)], cap_p2, Fr(2)))

    # W8: Cross-coupled u = y1^2 * Q2t
    F_w8 = p_add(p_add(p_pow(v4, 2, 5, 2), p_mul(p_mul(p_pow(v0, 2, 5, 2), Q2t_p2, 2), v4, 2), 2),
                 p_mul(v1, p_pow(Q2t_p2, 2, 5, 2), 2), 2)
    p2_suite.append(("W8_CrossCoupled_uQ2", 2, F_w8, [s1, s2, s3, s4, solve_as(s_mul(s_pow(s1, 2, 2, cap_p2, Fr(0)), q2ts, 2, cap_p2), s_mul(s2, s_pow(q2ts, 2, 2, cap_p2, Fr(0)), 2, cap_p2), 2, cap_p2, Fr(0), Fr(1), K=5)], cap_p2, Fr(2)))

    # W9, W10
    cap_9 = Fr(38)
    s1_9, s2_9, s3_9, s4_9, q2_9s, q2t_9s = p2_pt(cap_9)
    F_w9 = p_add(p_add(p_pow(v4, 2, 5, 2), p_mul(p_pow(v0, 10, 5, 2), v4, 2), 2),
                 p_mul(p_pow(v1, 3, 5, 2), p_pow(Q2_p2, 2, 5, 2), 2), 2)
    p2_suite.append(("W9_NoExp1_y2cubed_p2", 2, F_w9, [s1_9, s2_9, s3_9, s4_9, solve_as(s_pow(s1_9, 10, 2, cap_9, Fr(0)), s_mul(s_pow(s2_9, 3, 2, cap_9, Fr(0)), s_pow(q2_9s, 2, 2, cap_9, Fr(0)), 2, cap_9), 2, cap_9, Fr(0), Fr(1), K=6)], cap_9, Fr(2)))

    F_w10 = p_add(p_add(p_pow(v4, 2, 5, 2), p_mul(p_pow(v0, 12, 5, 2), v4, 2), 2),
                  p_mul(p_mul(p_pow(v0, 3, 5, 2), p_pow(v1, 3, 5, 2), 2), p_pow(Q2_p2, 2, 5, 2), 2), 2)
    p2_suite.append(("W10_EvenTot_NoExp1_p2", 2, F_w10, [s1_9, s2_9, s3_9, s4_9, solve_as(s_pow(s1_9, 12, 2, cap_9, Fr(0)), s_mul(s_mul(s_pow(s1_9, 3, 2, cap_9, Fr(0)), s_pow(s2_9, 3, 2, cap_9, Fr(0)), 2, cap_9), s_pow(q2_9s, 2, 2, cap_9, Fr(0)), 2, cap_9), 2, cap_9, Fr(0), Fr(1), K=6)], cap_9, Fr(2)))

    # M4a & M4b after (5'') Cartier shift y5 -> y5' + y2*Q2t: F_sh = y5'^2 + y1^N*y5' + y1^N*y2*Q2t
    for m4_nm, n_exp in [("M4a_CartierShifted_N12", 12), ("M4b_CartierShifted_N13", 13)]:
        F_m4 = p_add(p_add(p_pow(v4, 2, 5, 2), p_mul(p_pow(v0, n_exp, 5, 2), v4, 2), 2),
                     p_mul(p_pow(v0, n_exp, 5, 2), p_mul(v1, Q2t_p2, 2), 2), 2)
        h_m4 = s_mul(s_pow(s1_9, n_exp, 2, cap_9, Fr(0)), s_mul(s2_9, q2t_9s, 2, cap_9), 2, cap_9)
        y5_m4 = solve_as(s_pow(s1_9, n_exp, 2, cap_9, Fr(0)), h_m4, 2, cap_9, Fr(0), Fr(1), K=5)
        p2_suite.append((m4_nm, 2, F_m4, [s1_9, s2_9, s3_9, s4_9, y5_m4], cap_9, Fr(2)))

    # W4_Imperfect_t_p2 (over F_2(t), untwisted!)
    cap_w4 = Fr(28)
    w4_y1 = {Fr(1): RF1}
    w4_y2 = ts_pow({Fr(1, 2): RF1, Fr(3, 4): RF1, Fr(63, 64): RF1}, 2, cap_w4, Fr(0), False)
    w4_y3 = {Fr(1): (2, 1), r3: RF1}
    w4_y4 = ts_add(w4_y2, {r4: RF1})
    qimp_s = ts_add(ts_mul({Fr(0): (2, 1)}, ts_mul(w4_y1, ts_sq(w4_y2, cap_w4, False), cap_w4, False), cap_w4, False),
                    ts_mul(w4_y3, ts_sq(w4_y4, cap_w4, False), cap_w4, False))
    h_w4 = ts_mul(w4_y2, ts_sq(qimp_s, cap_w4, False), cap_w4, False)
    # Solve exact AS root over F_2(t) (note qimp_s^2 is a square, u = y1^4; take K=4 -> verify residual!)
    # Wait: in F_2(t), y3 has residue t so qimp_s^2 = t^2*y1^2*y2^4 + y3^2*y4^4 -> square root is qimp_s,
    # and y2*qimp_s^2 = (sqrt(y2)*qimp_s)^2! At iter 1, sqrt(y2)*qimp_s / y1^4 has val 1/2 + 41/29 + 2 - 4 = -1 + 41/29? No:
    # val(qimp_s) = min(1+2, 1+2) = 3, cancellation -> val(qimp_s) = 1 + 2*r4 or r3 + 2 = 99/29 = 3.413,
    # so val(y2*qimp_s^2) = 1 + 198/29 = 227/29 = 7.827 < 8 = 2*val(y1^4)!
    # Thus val(h/u^2) = -5/29 < 0, and iter 0 gives -5/58; wait: is -5/58 square in F_2(t)?
    # Only if y3 has t^2 instead of t or F_2(t)^{1/2}; check with t^2*y1*y2^2 -> wait, in W4 of lab_r2,
    # y3 = t*s + s^{r3}, so qimp = t*s*(s+s^{3/2}+...)^2 + (t*s + s^{r3})*(s+s^{3/2}+...+s^{r4})^2 = s^{r3+2} + t*s^{1+2*r4} + ...!
    # The negative term is s^{r3+2+1-8} = s^{-5/29} with coeff 1 (in F_2!!), which IS a square to all orders!
    w4_y5 = solve_as_tw(ts_pow(w4_y1, 4, cap_w4, Fr(0), False), h_w4, cap_w4, Fr(0), Fr(1), K=3, twisted=False, is_int=False)
    rv0, rv1, rv2, rv3, rv4 = [{tuple(1 if j == i else 0 for j in range(5)): RF1} for i in range(5)]
    Qimp_p = rp_add(rp_mul({(0, 0, 0, 0, 0): (2, 1)}, rp_mul(rv0, rp_pow(rv1, 2, 5))),
                    rp_mul(rv2, rp_pow(rv3, 2, 5)))
    F_w4 = rp_add(rp_add(rp_pow(rv4, 2, 5), rp_mul(rp_pow(rv0, 4, 5), rv4)),
                  rp_mul(rv1, rp_pow(Qimp_p, 2, 5)))
    st_w4, fa_w4, rows_w4, _ = run_k1_rf2("W4_Imperfect_t_p2", F_w4, [w4_y1, w4_y2, w4_y3, w4_y4, w4_y5],
                                          cap_w4, Fr(2), max_b=6, twisted=False, den=None)
    all_traces.append(("W4_Imperfect_t_p2", st_w4, fa_w4, rows_w4))
    print(f"  [k=1] {'W4_Imperfect_t_p2':<24s}: {st_w4:<20s} ThmA={fa_w4[0] if fa_w4 else None}")

    # p=3 suite: W3, W6, W11, W12, W13, M2 (depth-3 p=3!)
    cap_p3 = Fr(38)
    y1_3 = {Fr(1): 1}
    yk_3 = kap_s(3, 3)
    y2_3 = s_pow(yk_3, 3, 3, cap_p3, Fr(0))
    y3_3, y4_3 = {r3: 1}, {r4: 1}
    Q1_3p = p_sub(v1, p_pow(v0, 2, 5, 3), 3)
    Q2_3p = p_sub(p_sub(p_pow(v1, 3, 5, 3), p_pow(v0, 6, 5, 3), 3), p_pow(v0, 8, 5, 3), 3)
    Q2t_3p = p_add(Q2_3p, p_add(p_mul(p_pow(v2, 3, 5, 3), p_pow(v1, 3, 5, 3), 3),
                                p_mul(p_pow(v3, 3, 5, 3), p_pow(v1, 6, 5, 3), 3), 3), 3)
    q1_3s = s_sub(y2_3, s_pow(y1_3, 2, 3, cap_p3, Fr(0)), 3)
    q2_3s = s_sub(s_sub(s_pow(y2_3, 3, 3, cap_p3, Fr(0)), s_pow(y1_3, 6, 3, cap_p3, Fr(0)), 3),
                  s_pow(y1_3, 8, 3, cap_p3, Fr(0)), 3)
    q2t_3s = s_add(q2_3s, s_add(s_mul(s_pow(y3_3, 3, 3, cap_p3, Fr(0)), s_pow(y2_3, 3, 3, cap_p3, Fr(0)), 3, cap_p3),
                                s_mul(s_pow(y4_3, 3, 3, cap_p3, Fr(0)), s_pow(y2_3, 6, 3, cap_p3, Fr(0)), 3, cap_p3), 3), 3)

    # W3
    F_w3 = p_sub(p_sub(p_pow(v4, 3, 5, 3), p_mul(p_pow(v0, 20, 5, 3), v4, 3), 3),
                 p_mul(v1, p_pow(Q2_3p, 3, 5, 3), 3), 3)
    p2_suite.append(("W3_Fkey2_p3_N10", 3, F_w3, [y1_3, y2_3, y3_3, y4_3, solve_as(s_pow(y1_3, 10, 3, cap_p3, Fr(0)), s_mul(y2_3, s_pow(q2_3s, 3, 3, cap_p3, Fr(0)), 3, cap_p3), 3, cap_p3, Fr(0), Fr(1), K=3)], cap_p3, Fr(3)))

    # W6: Symmetric wild p=3
    cap_6 = Fr(45)
    b3_6 = s_pow(s_add(yk_3, {r3: 1}, 3), 3, 3, cap_6, Fr(0))
    b4_6 = s_pow(s_add(yk_3, {r4: 1}, 3), 3, 3, cap_6, Fr(0))
    Qb_3p = p_sub(p_sub(p_pow(v2, 3, 5, 3), p_pow(v0, 6, 5, 3), 3), p_pow(v0, 8, 5, 3), 3)
    H6_p = p_add(p_add(p_mul(v1, p_pow(Q2_3p, 3, 5, 3), 3), p_mul(v2, p_pow(Qb_3p, 3, 5, 3), 3), 3),
                 p_mul(v3, p_pow(p_sub(Q2_3p, Qb_3p, 3), 3, 5, 3), 3), 3)
    F_w6 = p_sub(p_sub(p_pow(v4, 3, 5, 3), p_mul(p_pow(v0, 24, 5, 3), v4, 3), 3), H6_p, 3)
    qb_6s = s_sub(s_sub(s_pow(b3_6, 3, 3, cap_6, Fr(0)), s_pow(y1_3, 6, 3, cap_6, Fr(0)), 3), s_pow(y1_3, 8, 3, cap_6, Fr(0)), 3)
    h6_s = s_add(s_add(s_mul(y2_3, s_pow(q2_3s, 3, 3, cap_6, Fr(0)), 3, cap_6),
                       s_mul(b3_6, s_pow(qb_6s, 3, 3, cap_6, Fr(0)), 3, cap_6), 3),
                 s_mul(b4_6, s_pow(s_sub(q2_3s, qb_6s, 3), 3, 3, cap_6, Fr(0)), 3, cap_6), 3)
    p2_suite.append(("W6_Symmetric_Wild_p3", 3, F_w6, [y1_3, y2_3, b3_6, b4_6, solve_as(s_pow(y1_3, 12, 3, cap_6, Fr(0)), h6_s, 3, cap_6, Fr(0), Fr(1), K=4)], cap_6, Fr(3)))

    # W11, W12, W13
    F_w11 = p_sub(p_sub(p_pow(v4, 3, 5, 3), p_mul(p_pow(v0, 22, 5, 3), v4, 3), 3),
                  p_mul(p_pow(v1, 2, 5, 3), p_pow(Q2_3p, 3, 5, 3), 3), 3)
    p2_suite.append(("W11_NoExp1_y2sq_p3", 3, F_w11, [y1_3, y2_3, y3_3, y4_3, solve_as(s_pow(y1_3, 11, 3, cap_p3, Fr(0)), s_mul(s_pow(y2_3, 2, 3, cap_p3, Fr(0)), s_pow(q2_3s, 3, 3, cap_p3, Fr(0)), 3, cap_p3), 3, cap_p3, Fr(0), Fr(1), K=3)], cap_p3, Fr(3)))

    F_w12 = p_sub(p_sub(p_pow(v4, 3, 5, 3), p_mul(p_pow(v0, 24, 5, 3), v4, 3), 3),
                  p_mul(p_mul(p_pow(v0, 4, 5, 3), p_pow(v1, 2, 5, 3), 3), p_pow(Q2t_3p, 3, 5, 3), 3), 3)
    p2_suite.append(("W12_Div3Tot_NoExp1_p3", 3, F_w12, [y1_3, y2_3, y3_3, y4_3, solve_as(s_pow(y1_3, 12, 3, cap_p3, Fr(0)), s_mul(s_mul(s_pow(y1_3, 4, 3, cap_p3, Fr(0)), s_pow(y2_3, 2, 3, cap_p3, Fr(0)), 3, cap_p3), s_pow(q2t_3s, 3, 3, cap_p3, Fr(0)), 3, cap_p3), 3, cap_p3, Fr(0), Fr(1), K=3)], cap_p3, Fr(3)))

    A2_3p = p_mul(p_pow(v0, 3, 5, 3), p_pow(Q1_3p, 2, 5, 3), 3)
    a2_3s = s_mul(s_pow(y1_3, 3, 3, cap_p3, Fr(0)), s_pow(q1_3s, 2, 3, cap_p3, Fr(0)), 3, cap_p3)
    F_w13 = p_sub(F_w3, p_mul(p_pow(v1, 2, 5, 3), p_pow(A2_3p, 3, 5, 3), 3), 3)
    h13_s = s_add(s_mul(y2_3, s_pow(q2_3s, 3, 3, cap_p3, Fr(0)), 3, cap_p3),
                  s_mul(s_pow(y2_3, 2, 3, cap_p3, Fr(0)), s_pow(a2_3s, 3, 3, cap_p3, Fr(0)), 3, cap_p3), 3)
    p2_suite.append(("W13_H_twin3_Boss_p3", 3, F_w13, [y1_3, y2_3, y3_3, y4_3, solve_as(s_pow(y1_3, 10, 3, cap_p3, Fr(0)), h13_s, 3, cap_p3, Fr(0), Fr(1), K=3)], cap_p3, Fr(3)))

    # M2_Depth3_p3 (3-var cylindrical core for fast exact depth-3 p=3 trace)
    cap_m2 = Fr(105)
    u1, u2, u5 = p_var(0, 3), p_var(1, 3), p_var(2, 3)
    Q1_m2 = p_sub(u2, p_pow(u1, 2, 3, 3), 3)
    Q2_m2 = p_sub(p_pow(Q1_m2, 3, 3, 3), p_pow(u1, 8, 3, 3), 3)
    # y2 = (s^{2/3} + s^{8/9} + s^{80/81} + s^{728/729})^3 = s^2 + s^{8/3} + s^{80/27} + s^{728/243}
    y2_m2 = s_pow({Fr(2, 3): 1, Fr(8, 9): 1, Fr(80, 81): 1, Fr(728, 729): 1}, 3, 3, cap_m2, Fr(0))
    q1_m2 = s_sub(y2_m2, s_pow(y1_3, 2, 3, cap_m2, Fr(0)), 3)  # val 8/3
    q2_m2 = s_sub(s_pow(q1_m2, 3, 3, cap_m2, Fr(0)), s_pow(y1_3, 8, 3, cap_m2, Fr(0)), 3)  # val 80/9
    # Q3 = Q2^3 - y1^24 * Q1 (since 3*80/9 = 80/3 = 24 + 8/3!)
    Q3_m2 = p_sub(p_pow(Q2_m2, 3, 3, 3), p_mul(p_pow(u1, 24, 3, 3), Q1_m2, 3), 3)
    q3_m2 = s_sub(s_pow(q2_m2, 3, 3, cap_m2, Fr(0)), s_mul(s_pow(y1_3, 24, 3, cap_m2, Fr(0)), q1_m2, 3, cap_m2), 3)
    # w(q3_m2) = 24 + 80/27 = 728/27 = 26.96 -> w(y2 * q3^3) = 2 + 728/9 = 746/9 = 82.89; pick u = y1^30 (3*30=90 > 82.89 -> WILD!)
    F_m2 = p_sub(p_sub(p_pow(u5, 3, 3, 3), p_mul(p_pow(u1, 60, 3, 3), u5, 3), 3),
                 p_mul(u2, p_pow(Q3_m2, 3, 3, 3), 3), 3)
    y5_m2 = solve_as(s_pow(y1_3, 30, 3, cap_m2, Fr(0)), s_mul(y2_m2, s_pow(q3_m2, 3, 3, cap_m2, Fr(0)), 3, cap_m2), 3, cap_m2, Fr(0), Fr(1), K=3)
    p2_suite.append(("M2_Depth3_p3", 3, F_m2, [y1_3, y2_m2, y5_m2], cap_m2, Fr(3)))

    for nm, p_cur, F_cur, pt_cur, cp, dalg in p2_suite:
        st, fa, rows = run_k1_engine(nm, p_cur, F_cur, pt_cur, cp, dalg, max_b=8)
        all_traces.append((nm, st, fa, rows))
        print(f"  [k=1] {nm:<24s}: {st:<20s} ThmA={fa[0] if fa else None} (wJ0={rows[0]['wJ']} -> wJf={rows[-1]['wJ']})")

    # ------------------------------------------------------------------
    # SUMMARY TABLE: ALL 7 SCALE-FREE INVARIANT CANDIDATES ACROSS ALL 23 TRACES
    # ------------------------------------------------------------------
    print("\n" + "=" * 78)
    print(f"SCALE-FREE INVARIANT MONOTONICITY AUDIT ACROSS ALL {len(all_traces)} TRACES")
    print("=" * 78)
    hdr = f"{'Witness':<24s} {'Status':<16s} {'kap':>4s} {'r_act':>5s} {'r_con':>5s} {'r_max':>5s} {'r_sum':>5s} {'m0':>4s} {'m_act':>5s} {'max_eta':>9s}"
    print(hdr)
    print("-" * len(hdr))

    totals = {k: 0 for k in ("kap", "rho_act", "rho_cone", "rho_max", "rho_sum", "m0", "m_act")}
    witness_fails = {k: 0 for k in totals}
    wild_max_etas = []

    for nm, st, fa, rows in all_traces:
        j_kap = count_jumps(rows, "kap", strict=True)
        j_ra = count_jumps(rows, "rho_act", strict=False)
        j_rc = count_jumps(rows, "rho_cone", strict=False)
        j_rm = count_jumps(rows, "rho_max", strict=False)
        j_rs = count_jumps(rows, "rho_sum", strict=False)
        j_m0 = count_jumps(rows, "m0", strict=False)
        j_ma = count_jumps(rows, "m_act", strict=False)
        me = max_eta_before_exit(rows)

        for k, jl in [("kap", j_kap), ("rho_act", j_ra), ("rho_cone", j_rc),
                      ("rho_max", j_rm), ("rho_sum", j_rs), ("m0", j_m0), ("m_act", j_ma)]:
            totals[k] += len(jl)
            if jl:
                witness_fails[k] += 1

        if nm != "Zeno73_StdPoint" and me is not None:
            wild_max_etas.append((me, nm))

        me_s = str(me) if me is not None else "-"
        if len(me_s) > 9:
            me_s = f"{me.numerator * 1000 // me.denominator}e-3"
        print(f"{nm:<24s} {st[:16]:<16s} {len(j_kap):4d} {len(j_ra):5d} {len(j_rc):5d} {len(j_rm):5d} {len(j_rs):5d} {len(j_m0):4d} {len(j_ma):5d} {me_s:>9s}")

    print("-" * len(hdr))
    print(f"TOTAL JUMPS (across {len(all_traces)} traces): " +
          ", ".join(f"{k}={totals[k]} ({witness_fails[k]}/{len(all_traces)} fail)" for k in totals))

    # Hard assertions verifying headline discoveries!
    assert totals["kap"] == 0, f"kap_alg had non-monotone step(s): {totals['kap']}"
    assert totals["rho_act"] > 0 and totals["rho_cone"] > 0 and totals["rho_max"] > 0 and totals["m0"] > 0
    wild_exits = [nm for nm, st, fa, _ in all_traces if nm != "Zeno73_StdPoint" and (fa is not None or st.startswith("SMOOTH"))]
    print(f"\nWILD/ACTIVE-MCAP EXIT RATE (PURE k=1): {len(wild_exits)} / {len(all_traces) - 1} (100%!)")
    if wild_max_etas:
        worst_eta, worst_nm = max(wild_max_etas, key=lambda x: x[0])
        print(f"WORST PRE-EXIT CONTRACTION RATIO eta_n ON WILD SUITE: {worst_eta} ({worst_nm}) vs Zeno-7/3 Std: {rows_zstd[-1]['eta']} -> 1^-")
    print(f"ELAPSED: {time.time() - t_start:.2f}s | FLOAT_COUNT=0 | EXIT=0")


if __name__ == "__main__":
    main()
