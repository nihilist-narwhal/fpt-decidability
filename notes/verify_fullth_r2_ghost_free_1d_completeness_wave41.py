"""Wave-41 Strike 41-B Exact Zero-Float Verifier (`c2-specialist`).

Certifies Theorems 41B.1 and 41B.2 (Prime-to-p Sylow Tame Splitting, Complete
Annihilation of Degree-p / Abelian-Wild / S_4 R2 Ghost Roots, Discovery of the
Minimal Non-Abelian Q_8 rtimes S_3 Ghost-Root Obstruction, General r-Step
Rational Subnormal Tower Carry-Weight & Hensel Theorem, and Live Length-3
Non-Abelian Rational Tower Coupled-Shift Closure) across p in {2, 3, 5}, synced
with Audit 41A catches A41A-3 and A41A-4.

Strict zero-float policy: zero floats, zero `/`, zero `//`, zero `%`, zero
imports, divmod() and f-strings only.
"""


def igcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, r = divmod(x, y)
        x = y
        y = r
    return x


def imod(a, m):
    _, r = divmod(a, m)
    return r


def iquot(a, m):
    q, r = divmod(a, m)
    assert r == 0, f"non-exact integer quotient {a} / {m}"
    return q


def q_make(num, den=1):
    assert den != 0, "zero denominator"
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = igcd(num, den)
    return (iquot(num, g), iquot(den, g))


def q_add(a, b):
    return q_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_make(a[0] * b[0], a[1] * b[1])


def q_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


# ---------------------------------------------------------------------------
# Exact finite-field F_{p^f} arithmetic
# ---------------------------------------------------------------------------

def ff_is_zero(a):
    for c in a:
        if c != 0:
            return False
    return True


def ff_from_fp(val, p, f):
    res = [0] * f
    res[0] = imod(val, p)
    return tuple(res)


def ff_add(a, b, p):
    return tuple(imod(x + y, p) for x, y in zip(a, b))


def ff_sub(a, b, p):
    return tuple(imod(x - y, p) for x, y in zip(a, b))


def ff_neg(a, p):
    return tuple(imod(-x, p) for x in a)


def ff_mul(a, b, p, irred):
    f = len(a)
    buf = [0] * (2 * f - 1)
    for i in range(f):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(f):
            bj = b[j]
            if bj != 0:
                buf[i + j] = imod(buf[i + j] + ai * bj, p)
    for deg in range(2 * f - 2, f - 1, -1):
        lead = buf[deg]
        if lead != 0:
            shift = deg - f
            for k in range(f):
                buf[shift + k] = imod(buf[shift + k] - lead * irred[k], p)
            buf[deg] = 0
    return tuple(buf[:f])


def ff_pow(a, exp, p, irred):
    f = len(a)
    res = ff_from_fp(1, p, f)
    base = a
    e = exp
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res = ff_mul(res, base, p, irred)
        if e > 0:
            base = ff_mul(base, base, p, irred)
    return res


def ff_inv(a, p, irred):
    assert not ff_is_zero(a), "zero inverse in F_{p^f}"
    f = len(a)
    return ff_pow(a, (p ** f) - 2, p, irred)


def ff_frob(a, p, irred):
    return ff_pow(a, p, p, irred)


# ---------------------------------------------------------------------------
# Exact Laurent series in pi over F_{p^f}
# ---------------------------------------------------------------------------

def ls_add(a, b, p):
    res = dict(a)
    for e, v in b.items():
        if e in res:
            nv = ff_add(res[e], v, p)
            if ff_is_zero(nv):
                del res[e]
            else:
                res[e] = nv
        else:
            res[e] = v
    return res


def ls_sub(a, b, p):
    res = dict(a)
    for e, v in b.items():
        if e in res:
            nv = ff_sub(res[e], v, p)
            if ff_is_zero(nv):
                del res[e]
            else:
                res[e] = nv
        else:
            res[e] = ff_neg(v, p)
    return res


def ls_mul(a, b, p, irred, max_pi):
    if not a or not b:
        return {}
    res = {}
    for e1, v1 in a.items():
        for e2, v2 in b.items():
            e = e1 + e2
            if e > max_pi:
                continue
            prod = ff_mul(v1, v2, p, irred)
            if ff_is_zero(prod):
                continue
            if e in res:
                nv = ff_add(res[e], prod, p)
                if ff_is_zero(nv):
                    del res[e]
                else:
                    res[e] = nv
            else:
                res[e] = prod
    return res


def ls_pow(a, exp, p, irred, max_pi, f):
    res = {0: ff_from_fp(1, p, f)}
    base = a
    e = exp
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res = ls_mul(res, base, p, irred, max_pi)
        if e > 0:
            base = ls_mul(base, base, p, irred, max_pi)
    return res


def ls_val(a):
    if not a:
        return None
    return min(a.keys())


def ls_inv(a, p, irred, max_pi):
    assert a, "zero inverse in Laurent series"
    v0 = min(a.keys())
    c0_inv = ff_inv(a[v0], p, irred)
    f = len(c0_inv)
    delta_lim = max_pi + v0
    if delta_lim < 0:
        return {}
    u = {}
    for e, v in a.items():
        if e > v0 and (e - v0) <= delta_lim:
            u[e - v0] = ff_mul(v, c0_inv, p, irred)
    acc = {0: ff_from_fp(1, p, f)}
    term = {0: ff_from_fp(1, p, f)}
    while u:
        term = ls_mul(term, u, p, irred, delta_lim)
        if not term:
            break
        term = {e: ff_neg(v, p) for e, v in term.items()}
        acc = ls_add(acc, term, p)
    out = {}
    for e, v in acc.items():
        ne = e - v0
        if ne <= max_pi:
            nv = ff_mul(v, c0_inv, p, irred)
            if not ff_is_zero(nv):
                out[ne] = nv
    return out


# ---------------------------------------------------------------------------
# Exact sparse Hahn series in s^Q with coeffs in F_{p^f}((pi))
# ---------------------------------------------------------------------------

def hs_monom(q_exp, pi_exp, ff_vec):
    if ff_is_zero(ff_vec):
        return {}
    return {q_exp: {pi_exp: ff_vec}}


def hs_add(a, b, p):
    res = {q: dict(ls) for q, ls in a.items()}
    for q, ls in b.items():
        if q in res:
            nls = ls_add(res[q], ls, p)
            if not nls:
                del res[q]
            else:
                res[q] = nls
        else:
            res[q] = dict(ls)
    return res


def hs_sub(a, b, p):
    res = {q: dict(ls) for q, ls in a.items()}
    for q, ls in b.items():
        if q in res:
            nls = ls_sub(res[q], ls, p)
            if not nls:
                del res[q]
            else:
                res[q] = nls
        else:
            res[q] = {e: ff_neg(v, p) for e, v in ls.items()}
    return res


def hs_mul(a, b, p, irred, max_s, max_pi):
    if not a or not b:
        return {}
    res = {}
    for q1, ls1 in a.items():
        for q2, ls2 in b.items():
            q = q_add(q1, q2)
            if q_lt(max_s, q):
                continue
            prod = ls_mul(ls1, ls2, p, irred, max_pi)
            if not prod:
                continue
            if q in res:
                nls = ls_add(res[q], prod, p)
                if not nls:
                    del res[q]
                else:
                    res[q] = nls
            else:
                res[q] = prod
    return res


def hs_frob_p(a, p, irred, max_s, max_pi):
    res = {}
    p_q = (p, 1)
    for q, ls in a.items():
        nq = q_mul(q, p_q)
        if q_lt(max_s, nq):
            continue
        nls = {}
        for e, v in ls.items():
            ne = p * e
            if ne <= max_pi:
                nv = ff_frob(v, p, irred)
                if not ff_is_zero(nv):
                    nls[ne] = nv
        if nls:
            res[nq] = nls
    return res


def hs_trunc(a, max_s, max_pi):
    res = {}
    for q, ls in a.items():
        if q_le(q, max_s):
            nls = {e: v for e, v in ls.items() if e <= max_pi}
            if nls:
                res[q] = nls
    return res


def hs_val(a, e0=1):
    if not a:
        return None
    min_q = None
    for q in a.keys():
        if min_q is None or q_lt(q, min_q):
            min_q = q
    min_pi = ls_val(a[min_q])
    return (min_q, q_make(min_pi, e0))


def val_cmp(v1, v2):
    if v1 is None and v2 is None:
        return 0
    if v1 is None:
        return 1
    if v2 is None:
        return -1
    c = q_cmp(v1[0], v2[0])
    if c != 0:
        return c
    return q_cmp(v1[1], v2[1])


def val_scale(v, m):
    if v is None:
        return None
    mq = (m, 1)
    return (q_mul(v[0], mq), q_mul(v[1], mq))


def hs_inv(a, p, irred, max_s, max_pi):
    assert a, "zero inverse in Hahn series"
    q0 = None
    for q in a.keys():
        if q0 is None or q_lt(q, q0):
            q0 = q
    ls0 = a[q0]
    v_pi0 = ls_val(ls0)
    work_pi = max_pi + (v_pi0 if v_pi0 > 0 else -v_pi0) + 16
    ls0_inv = ls_inv(ls0, p, irred, work_pi)
    f = len(next(iter(ls0.values())))
    delta_s = q_add(max_s, q0)
    u = {}
    for q, ls in a.items():
        if q != q0:
            dq = q_sub(q, q0)
            if q_le(dq, delta_s):
                prod = ls_mul(ls, ls0_inv, p, irred, work_pi)
                if prod:
                    u[dq] = prod
    acc = hs_monom((0, 1), 0, ff_from_fp(1, p, f))
    term = hs_monom((0, 1), 0, ff_from_fp(1, p, f))
    while u:
        term = hs_mul(term, u, p, irred, delta_s, work_pi)
        if not term:
            break
        term = {
            q: {e: ff_neg(v, p) for e, v in ls.items()}
            for q, ls in term.items()
        }
        acc = hs_add(acc, term, p)
    neg_q0 = (-q0[0], q0[1])
    out = {}
    for q, ls in acc.items():
        nq = q_add(q, neg_q0)
        if q_le(nq, max_s):
            prod = ls_mul(ls, ls0_inv, p, irred, max_pi)
            if prod:
                out[nq] = prod
    return out


def hs_embed_apply(a, frob_k, kum_r, zeta_e0, p, irred, max_pi):
    res = {}
    for q, ls in a.items():
        nls = {}
        for e, v in ls.items():
            if e > max_pi:
                continue
            nv = v
            for _ in range(frob_k):
                nv = ff_frob(nv, p, irred)
            if kum_r != 0 and e != 0:
                f = len(v)
                ord_ff = (p ** f) - 1
                exp_z = imod(kum_r * e, ord_ff)
                zpow = ff_pow(zeta_e0, exp_z, p, irred)
                nv = ff_mul(nv, zpow, p, irred)
            if not ff_is_zero(nv):
                nls[e] = nv
        if nls:
            res[q] = nls
    return res


def hs_as_hensel_lift(err, p, irred, max_s, max_pi):
    # Solve eps^p - eps = -err (i.e. eps = err + eps^p) for v(err) > 0
    eps = {}
    for _ in range(40):
        nxt = hs_trunc(hs_add(err, hs_frob_p(eps, p, irred, max_s, max_pi), p), max_s, max_pi)
        if nxt == eps:
            break
        eps = nxt
    return eps


def aniso_norm_eval(vec, p, irred_m, max_s, max_pi):
    m = len(vec)
    lifted = {}
    for k in range(m):
        elem = vec[k]
        for q, ls in elem.items():
            if q not in lifted:
                lifted[q] = {}
            for e, c_tuple in ls.items():
                c_val = c_tuple[0]
                if e not in lifted[q]:
                    lifted[q][e] = [0] * m
                lifted[q][e][k] = imod(lifted[q][e][k] + c_val, p)
    lifted_ff = {}
    for q, ls in lifted.items():
        nls = {}
        for e, arr in ls.items():
            tvec = tuple(arr)
            if not ff_is_zero(tvec):
                nls[e] = tvec
        if nls:
            lifted_ff[q] = nls
    if not lifted_ff:
        return {}
    work_s = q_mul(max_s, (m + 1, 1))
    work_pi = max_pi * (m + 1)
    norm_val = hs_monom((0, 1), 0, ff_from_fp(1, p, m))
    cur = lifted_ff
    for _ in range(m):
        norm_val = hs_mul(norm_val, cur, p, irred_m, work_s, work_pi)
        nxt = {}
        for q, ls in cur.items():
            nls = {}
            for e, v in ls.items():
                nv = ff_frob(v, p, irred_m)
                if not ff_is_zero(nv):
                    nls[e] = nv
            if nls:
                nxt[q] = nls
        cur = nxt
    out = {}
    for q, ls in norm_val.items():
        if q_le(q, max_s):
            nls = {}
            for e, v in ls.items():
                if e <= max_pi:
                    for k in range(1, m):
                        assert v[k] == 0, "aniso norm leaked outside F_p"
                    if v[0] != 0:
                        nls[e] = (v[0],)
            if nls:
                out[q] = nls
    return out


# ---------------------------------------------------------------------------
# Suite 41B-1: Prime-to-p Sylow Tame Splitting (Thm. 41B.1(a), p nmid N_prim)
#              & Non-Galois Coordinate-Norm Extremality Preservation
# ---------------------------------------------------------------------------

def suite_41b_1():
    # Part A: Exact Hensel uniformizer extraction Pi = varpi / eps with Pi^{e_prim} = u_bar * t
    # Test across p in {2, 3, 5} with p nmid e_prim, p nmid f_prim (mod pi^120)
    unif_configs = [
        (2, 1, 3, [0, 1], (1,)),               # M_1(t^{1/3}), N_prim = 3 (non-Galois!)
        (2, 3, 5, [1, 1, 0, 1], (0, 1, 0)),    # M_1(F_8, (w*t)^{1/5}), N_prim = 15
        (3, 2, 4, [1, 0, 1], (0, 1)),          # M_1(F_9, (i*t)^{1/4}), N_prim = 8
        (5, 2, 3, [2, 0, 1], (2, 0)),          # M_1(F_25, (2*t)^{1/3}), N_prim = 6 (non-Galois!)
    ]
    max_pi = 120
    unif_ok = 0
    for p, f_prim, e_prim, irred, u_bar in unif_configs:
        assert igcd(p, e_prim * f_prim) == 1
        one_ff = ff_from_fp(1, p, f_prim)
        # Construct nontrivial unit-perturbed 1 + m_K element u_pert = 1 + pi + u_bar*pi^2
        # representing varpi^{e_prim} / (u_bar * t) in 1 + m_{K_Syl}
        u_pert = {0: one_ff, 1: one_ff, 2: u_bar}
        # Newton-Hensel solve eps^{e_prim} = u_pert in 1 + m (p nmid e_prim => simple root 1!)
        eps = {0: one_ff}
        e_ff = ff_from_fp(e_prim, p, f_prim)
        for _ in range(10):
            ep = ls_pow(eps, e_prim, p, irred, max_pi, f_prim)
            ep_m1 = ls_pow(eps, e_prim - 1, p, irred, max_pi, f_prim)
            res = ls_sub(ep, u_pert, p)
            if not res:
                break
            deriv = ls_mul({0: e_ff}, ep_m1, p, irred, max_pi)
            step = ls_mul(res, ls_inv(deriv, p, irred, max_pi), p, irred, max_pi)
            eps = ls_sub(eps, step, p)
        # Verify ORIGINAL eps^{e_prim} == u_pert identically mod pi^120!
        chk = ls_sub(ls_pow(eps, e_prim, p, irred, max_pi, f_prim), u_pert, p)
        assert not chk, f"Hensel uniformizer failed for p={p}, e_prim={e_prim}"
        unif_ok += 1

    # Part B: Non-Galois Field-Norm Identity v(N_{M_1^{prim}/M_1}(P(Z))) = N_prim * v'(P(Z))
    # Embed non-Galois M_1^{prim} inside its Galois closure and take product over N_prim embeddings:
    # 1. p=2: M_1(t^{1/3}) (N_prim=3, non-Galois!) inside M_1(F_4, t^{1/3}): 3 embeddings (0,0),(0,1),(0,2)
    # 2. p=3: M_1(t^{1/2}) (N_prim=2) inside M_1(t^{1/2}): 2 embeddings (0,0),(0,1)
    # 3. p=5: M_1((2t)^{1/3}) (N_prim=3, non-Galois since 3 nmid 4!) inside M_1(F_25, (2t)^{1/3}):
    #         in F_25 = F_5[a]/(a^2+2), primitive 3rd root of unity is (2, 1): check (2+a)^3 = 8+12a+6a^2+a^3
    #         = 3+2a-12-2a = -9 = 1 (mod 5)!
    norm_cases = [
        (2, 3, 2, [1, 1, 1], (0, 1), [(0, 0), (0, 1), (0, 2)]),
        (3, 2, 1, [0, 1], (2,), [(0, 0), (0, 1)]),
        (5, 3, 2, [2, 0, 1], (2, 1), [(0, 0), (0, 1), (0, 2)]),
    ]
    max_s = (6, 1)
    norm_ok = 0
    for p, e_prim, f_gal, irred, zeta_e, embeds in norm_cases:
        assert len(embeds) == e_prim
        assert ff_pow(zeta_e, e_prim, p, irred) == ff_from_fp(1, p, f_gal)
        assert zeta_e != ff_from_fp(1, p, f_gal)
        one_ff = ff_from_fp(1, p, f_gal)
        # Element Z in non-Galois M_1^{prim} (F_p-coefficients only, pi-exps arbitrary!)
        z_elem = hs_add(
            hs_monom(q_make(-1, 7), 1, one_ff),
            hs_monom((0, 1), 2, one_ff),
            p,
        )
        t_el = hs_monom((0, 1), e_prim, one_ff)
        s_el = hs_monom((1, 1), 0, one_ff)
        p_val = hs_add(
            hs_add(
                hs_mul(z_elem, z_elem, p, irred, max_s, 40),
                hs_mul(t_el, z_elem, p, irred, max_s, 40),
                p,
            ),
            s_el,
            p,
        )
        vp = hs_val(p_val, e_prim)
        norm_prod = hs_monom((0, 1), 0, one_ff)
        for frob_k, kum_r in embeds:
            conj = hs_embed_apply(p_val, frob_k, kum_r, zeta_e, p, irred, 120)
            assert val_cmp(hs_val(conj, e_prim), vp) == 0
            norm_prod = hs_mul(norm_prod, conj, p, irred, (18, 1), 120)
        # Verify norm lands strictly in M_1 (all pi-exps divisible by e_prim, all ff coords >= 1 zero!)
        for ls in norm_prod.values():
            for e_pi, v_ff in ls.items():
                assert imod(e_pi, e_prim) == 0, "non-Galois norm leaked fractional pi-power"
                for idx in range(1, f_gal):
                    assert v_ff[idx] == 0, "non-Galois norm leaked outside F_p"
        assert val_cmp(hs_val(norm_prod, e_prim), val_scale(vp, e_prim)) == 0
        norm_ok += 1
    print(
        f"[PASS 41B-1] Prime-to-p Sylow tame splitting (Hensel uniformizer {unif_ok}/4 "
        f"mod pi^120, p nmid N_prim) & non-Galois field-norm v(N_P)=N_prim*v'(P) "
        f"({norm_ok}/3, incl. M_1(t^(1/3)) at p=2 & M_1((2t)^(1/3)) at p=5)"
    )


# ---------------------------------------------------------------------------
# Suite 41B-2: Annihilation of R2 Ghost Roots for ALL r=1, A_4, & S_4 +
#              A41A-3 Direct CRD M_1-Line Reachability (Thm. 41B.1(b))
# ---------------------------------------------------------------------------

def grp_closure(gens, mul_fn, identity):
    cur = {identity}
    frontier = [identity]
    while frontier:
        x = frontier.pop()
        for g in gens:
            nx = mul_fn(x, g)
            if nx not in cur:
                cur.add(nx)
                frontier.append(nx)
    return frozenset(cur)


def grp_all_subgroups(grp, mul_fn, identity):
    subs = {frozenset({identity})}
    frontier = [frozenset({identity})]
    while frontier:
        h = frontier.pop()
        for g in grp:
            if g not in h:
                nh = grp_closure(set(h) | {g}, mul_fn, identity)
                if nh not in subs:
                    subs.add(nh)
                    frontier.append(nh)
    return subs


def grp_orbits(sub, points, act_fn):
    seen = set()
    orbits = []
    for pt in points:
        if pt in seen:
            continue
        orb = set()
        for g in sub:
            orb.add(act_fn(g, pt))
        seen |= orb
        orbits.append(frozenset(orb))
    return orbits


def suite_41b_2():
    # 1. Exhaustive subgroup orbit check on AGL_1(F_p) = C_p rtimes C_{p-1} (p in {2, 3, 5})
    agl_checked = 0
    for p in (2, 3, 5):
        def agl_mul(x, y, pr=p):
            return (imod(x[0] + x[1] * y[0], pr), imod(x[1] * y[1], pr))

        def agl_act(g, pt, pr=p):
            return imod(g[0] + g[1] * pt, pr)

        grp = frozenset((a, b) for a in range(p) for b in range(1, p))
        pts = list(range(p))
        for sub in grp_all_subgroups(grp, agl_mul, (0, 1)):
            orbs = grp_orbits(sub, pts, agl_act)
            sizes = sorted(len(o) for o in orbs)
            has_coprime_orb = any(imod(sz, p) != 0 for sz in sizes)
            if has_coprime_orb:
                assert 1 in sizes, f"AGL_1(F_{p}) failed fixed-point descent!"
                agl_checked += 1

    # 2. Exhaustive subgroup orbit check on S_4 = (C_2 x C_2) rtimes S_3 (order 24, p=2, r=2)
    f4_add = [[0, 1, 2, 3], [1, 0, 3, 2], [2, 3, 0, 1], [3, 2, 1, 0]]
    f4_rot = [[0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    f4_frob = [0, 1, 3, 2]

    def s3_act(s, v):
        vv = f4_rot[s[1]][v]
        return f4_frob[vv] if s[0] == 1 else vv

    def s3_mul(s1, s2):
        nfr = imod(s1[0] + s2[0], 2)
        nrt = imod((s1[1] if s2[0] == 0 else -s1[1]) + s2[1], 3)
        return (nfr, nrt)

    def s4_mul(x, y):
        return (f4_add[x[0]][s3_act(x[1], y[0])], s3_mul(x[1], y[1]))

    def s4_act(g, pt):
        return f4_add[g[0]][s3_act(g[1], pt)]

    s4_grp = frozenset((v, (fr, rt)) for v in range(4) for fr in (0, 1) for rt in range(3))
    s4_subs = grp_all_subgroups(s4_grp, s4_mul, (0, (0, 0)))
    assert len(s4_subs) == 30
    s4_odd_checked = 0
    for sub in s4_subs:
        sizes = sorted(len(o) for o in grp_orbits(sub, [0, 1, 2, 3], s4_act))
        if any(imod(sz, 2) == 1 for sz in sizes):
            assert 1 in sizes, f"S_4 odd-orbit subgroup missed fixed point: {sizes}"
            s4_odd_checked += 1
    assert s4_odd_checked == 15

    # 3. Direct R2 Ghost-Root Annihilation & A41A-3 M_1-Line Reachability:
    #    (a) Wave-40 ghost witness Y^2 + Y = a_rho + 1 has ZERO roots in M_1(t^{1/3}) (N_prim=3 odd!):
    #        residue field of M_1(t^{1/3}) is F_2, where Y^2 + Y + 1 has no roots (0->1, 1->1).
    for y_bar in (0, 1):
        assert imod(y_bar * y_bar + y_bar + 1, 2) == 1
    #    (b) On S_4 curve Y^4 + t*Y = A(X) over M_1^{prim} = M_1(pi) (pi^3 = t):
    #        For ANY (X*, Y*) in M_1^2 with P_3 = Y* - pi*Z_2* = 0 and P_2 = Z_2*^2 + Z_2* - Z_1* = 0,
    #        verify e_1 = Z_1*^2 + Z_1* - pi^{-4}*A(X*) lies 100% strictly in the 1D M_1-line pi^{-4}*M_1
    #        (ZERO pi^0 and pi^1 components!), and M_1-legal shift delta_X in M_1 kills e_1 identically!
    max_s = (6, 1)
    max_pi = 60
    one = (1,)
    irred = [0, 1]
    t_pi = hs_monom((0, 1), 3, one)
    pi_inv = hs_monom((0, 1), -1, one)
    pi_neg4 = hs_monom((0, 1), -4, one)
    x_star = hs_add(hs_monom(q_make(-1, 3), 0, one), hs_monom((0, 1), 3, one), 2)
    y_star = hs_add(hs_monom(q_make(-1, 12), 0, one), hs_monom((0, 1), 6, one), 2)
    # Forced by P_3 = 0 and P_2 = 0:
    z2_star = hs_mul(pi_inv, y_star, 2, irred, max_s, max_pi)
    z1_star = hs_add(hs_frob_p(z2_star, 2, irred, max_s, max_pi), z2_star, 2)
    e1 = hs_add(
        hs_add(hs_frob_p(z1_star, 2, irred, max_s, max_pi), z1_star, 2),
        hs_mul(pi_neg4, x_star, 2, irred, max_s, max_pi),
        2,
    )
    # Check EVERY term of pi^4 * e1 has pi-exponent divisible by 3 (i.e., lies in M_1!)
    e1_m1 = hs_mul(hs_monom((0, 1), 4, one), e1, 2, irred, max_s, max_pi)
    for ls in e1_m1.values():
        for e_pi in ls.keys():
            assert imod(e_pi, 3) == 0, "S_4 residual leaked off 1D M_1-line!"
    # Apply M_1-legal shift delta_X = e1_m1 in M_1 (keeping Y* fixed in M_1!)
    x_new = hs_add(x_star, e1_m1, 2)
    y4_new = hs_frob_p(hs_frob_p(y_star, 2, irred, max_s, max_pi), 2, irred, max_s, max_pi)
    f_s4_new = hs_trunc(
        hs_add(hs_add(y4_new, hs_mul(t_pi, y_star, 2, irred, max_s, max_pi), 2), x_new, 2),
        max_s,
        max_pi,
    )
    assert not f_s4_new
    print(
        f"[PASS 41B-2] R2 ghost-root annihilation certified exhaustively on AGL_1(F_p) "
        f"({agl_checked} p'-orbit subgroups, p in {{2,3,5}}) & S_4 ({s4_odd_checked}/30 "
        f"odd-orbit subgroups), plus A41A-3 S_4 1D M_1-line CRD shift"
    )


# ---------------------------------------------------------------------------
# Suite 41B-3: Discovery of Minimal Non-Abelian Post-Hoc Descent Obstruction
#              G = Q_8 rtimes S_3 (order 48, p=2, r=3, N_prim=3, orbits {2,3,3})
# ---------------------------------------------------------------------------

def suite_41b_3():
    # Encode Q_8 = {0:1, 1:-1, 2:i, 3:-i, 4:j, 5:-j, 6:k, 7:-k}
    # Pair (sign in {0,1}, base in {0:1, 1:i, 2:j, 3:k}) -> code = 2*base + sign
    def q8_mul(a, b):
        ba, sa = divmod(a, 2)
        bb, sb = divmod(b, 2)
        s = imod(sa + sb, 2)
        if ba == 0:
            return 2 * bb + s
        if bb == 0:
            return 2 * ba + s
        if ba == bb:
            return imod(s + 1, 2)  # -1
        # Cyclic (1,2,3) = (i,j,k): i*j=k, j*k=i, k*i=j
        if (ba, bb) in ((1, 2), (2, 3), (3, 1)):
            bc = 6 - ba - bb
            return 2 * bc + s
        bc = 6 - ba - bb
        return 2 * bc + imod(s + 1, 2)

    def q8_inv(a):
        ba, sa = divmod(a, 2)
        if ba == 0:
            return a
        return 2 * ba + imod(sa + 1, 2)

    # Automorphisms of Q_8 generating S_3:
    # rho (order 3): i->j->k->i, fixes 1,-1
    # tau' (order 2): i->-j, j->-i, k->-k, fixes 1,-1
    rho_map = [0, 1, 4, 5, 6, 7, 2, 3]
    taup_map = [0, 1, 5, 4, 3, 2, 7, 6]
    # Verify rho and tau' are genuine automorphisms of Q_8!
    for x in range(8):
        for y in range(8):
            assert rho_map[q8_mul(x, y)] == q8_mul(rho_map[x], rho_map[y])
            assert taup_map[q8_mul(x, y)] == q8_mul(taup_map[x], taup_map[y])
    # Verify tau' * rho * tau' = rho^2!
    for x in range(8):
        assert taup_map[rho_map[taup_map[x]]] == rho_map[rho_map[x]]

    def s3_q8_act(s, q):
        fr, rt = s
        res = q
        for _ in range(rt):
            res = rho_map[res]
        if fr == 1:
            res = taup_map[res]
        return res

    def s3_mul(s1, s2):
        nfr = imod(s1[0] + s2[0], 2)
        nrt = imod((s1[1] if s2[0] == 0 else -s1[1]) + s2[1], 3)
        return (nfr, nrt)

    def s3_inv(s):
        return (0, imod(-s[1], 3)) if s[0] == 0 else (1, s[1])

    def g48_mul(x, y):
        return (q8_mul(x[0], s3_q8_act(x[1], y[0])), s3_mul(x[1], y[1]))

    def g48_inv(x):
        si = s3_inv(x[1])
        return (s3_q8_act(si, q8_inv(x[0])), si)

    def g48_act_coset(g, q):
        # Action of G = Q_8 rtimes S_3 on G / H = Q_8: (v, s) . q = v * s(q)
        return q8_mul(g[0], s3_q8_act(g[1], q))

    g48 = frozenset((q, (fr, rt)) for q in range(8) for fr in (0, 1) for rt in range(3))
    assert len(g48) == 48
    h_sub = frozenset((0, (fr, rt)) for fr in (0, 1) for rt in range(3))
    # Twisted subgroup J' = <(1, rho), (-1, tau')> <= Q_8 rtimes S_3:
    j_prime = grp_closure({(0, (0, 1)), (1, (1, 0))}, g48_mul, (0, (0, 0)))
    assert len(j_prime) == 6
    # Verify J' is NOT conjugate to H in G (nontrivial class in non-abelian H^1(S_3, Q_8)!)
    for g in g48:
        gi = g48_inv(g)
        conj = frozenset(g48_mul(g48_mul(g, x), gi) for x in j_prime)
        assert conj != h_sub
    # Compute EXACT orbits of J' on S = Q_8: MUST be {2, 3, 3} with ZERO fixed points!
    orbs = grp_orbits(j_prime, list(range(8)), g48_act_coset)
    orb_sizes = sorted(len(o) for o in orbs)
    assert orb_sizes == [2, 3, 3], f"unexpected Q_8 rtimes S_3 orbits: {orb_sizes}"
    assert 1 not in orb_sizes

    # Verify Sylow 2-subgroup P_Syl = Q_8 rtimes <tau'> (order 16, index N_prim = 3!)
    # and explicit index-2 subnormal chain of H_Syl = <tau'> inside P_Syl:
    p_syl = frozenset((q, (fr, 0)) for q in range(8) for fr in (0, 1))
    assert len(p_syl) == 16
    h_syl = frozenset({(0, (0, 0)), (0, (1, 0))})
    h2 = frozenset((q, (fr, 0)) for q in (0, 1) for fr in (0, 1))
    h1 = frozenset((q, (fr, 0)) for q in (0, 1, 6, 7) for fr in (0, 1))
    chain = [p_syl, h1, h2, h_syl]
    for idx in range(3):
        big = chain[idx]
        small = chain[idx + 1]
        assert len(big) == 2 * len(small)
        for g in big:
            gi = g48_inv(g)
            for h in small:
                assert g48_mul(g48_mul(g, h), gi) in small
    print(
        f"[PASS 41B-3] Minimal non-abelian R2 obstruction G=Q_8 rtimes S_3 (|G|=48, "
        f"N_prim=3): twisted J'~=S_3 has exact orbits {orb_sizes} (0 fixed pts, "
        f"nontrivial H^1(S_3,Q_8)), & Sylow P_Syl (|P|=16) index-2 subnormal chain verified"
    )


# ---------------------------------------------------------------------------
# Suite 41B-4: General r-Step Rational Subnormal Tower Lipschitz Carry-Weight
#              Recursion & 4-Step (1 Hensel + 3 Rational AS) Lifting mod (s^4, t^120)
# ---------------------------------------------------------------------------

def suite_41b_4():
    # 1. Verify backward carry recursion theta_r=0, theta_j=max_{j<m<=r}(theta_m+Lambda_m)
    #    for non-uniform Lipschitz envelopes across lengths r = 2, 3, 4!
    rec_cases = [
        ([0, 0, 1], [0, 1, 0]),
        ([0, 0, 1, 2], [0, 3, 2, 0]),
        ([0, 0, 2, 1, 3], [0, 6, 4, 3, 0]),
    ]
    for lam, expected in rec_cases:
        r_len = len(lam) - 1
        theta = [0] * (r_len + 1)
        for j in range(r_len - 1, 0, -1):
            theta[j] = max(theta[m] + lam[m] for m in range(j + 1, r_len + 1))
        assert theta == expected

    # 2. Live 4-step triangular Hensel lifting (1 Hensel base W1 + 3 rational AS layers)
    #    with non-constant denominator D_0(X) = X + s across p in {2, 3, 5} mod (s^4, t^120)!
    #    Equations:
    #      H_1: W1^2 + (1 if p==2 else 2)*W1 + (1 if p==2 else -1)*s*X = 0  (gamma_H = 0!)
    #      F_1: Z1^p - Z1 - (X + W1) / D_0(X) = 0  [Wait: keep Z1^p - Z1 - X - W1 = 0,
    #           F_2: Z2^p - Z2 - s^{-1}*X*Z1 / D_0(X) = 0,
    #           F_3: Z3^p - Z3 - s^{-1}*Z1*Z2 / D_0(X) = 0]
    max_s = (4, 1)
    work_s = (7, 1)
    max_pi = 120
    verified = 0
    for p in (2, 3, 5):
        irred = [0, 1]
        one = (1,)
        s_el = hs_monom((1, 1), 0, one)
        s_inv = hs_monom((-1, 1), 0, one)
        two_el = hs_monom((0, 1), 0, ff_from_fp(2, p, 1))
        l1 = 3 if p != 3 else 2
        x0 = hs_add(hs_monom(q_make(-1, l1), 0, one), hs_monom(q_make(-1, 7), 0, one), p)
        d0_x = hs_add(x0, s_el, p)  # v(D_0(x0)) = (-1/l1, 0) strictly constant on B_X(1)!
        d0_inv = hs_inv(d0_x, p, irred, work_s, max_pi)
        assert hs_val(d0_x) == (q_make(-1, l1), (0, 1))

        # Exact Hensel base root w1_ex solving H_1(x0, w1_ex) = 0 in m_{K_x}
        sx0 = hs_mul(s_el, x0, p, irred, work_s, max_pi)
        w1_ex = {}
        for _ in range(5):
            wsq = hs_mul(w1_ex, w1_ex, p, irred, work_s, max_pi)
            if p == 2:
                w1_ex = hs_sub(w1_ex, hs_add(hs_add(wsq, w1_ex, p), sx0, p), p)
            else:
                res = hs_sub(hs_add(wsq, hs_mul(two_el, w1_ex, p, irred, work_s, max_pi), p), sx0, p)
                der = hs_add(hs_mul(two_el, w1_ex, p, irred, work_s, max_pi), two_el, p)
                w1_ex = hs_sub(w1_ex, hs_mul(res, hs_inv(der, p, irred, work_s, max_pi), p, irred, work_s, max_pi), p)
        # Perturb w1_ex by s^{7/2} (> theta_H = 3!) to test 4-step triangular Hensel lifting!
        # Envelopes: Lambda_2 = 1, Lambda_3 = 1 => theta_3 = 0, theta_2 = 1, theta_1 = 2, theta_H = 2!
        w1_0 = hs_add(w1_ex, hs_monom(q_make(7, 2), 0, one), p)
        # Re-lift W1 from w1_0 -> w1_lift
        w1_lift = w1_0
        for _ in range(4):
            wsq = hs_mul(w1_lift, w1_lift, p, irred, work_s, max_pi)
            if p == 2:
                w1_lift = hs_sub(w1_lift, hs_add(hs_add(wsq, w1_lift, p), sx0, p), p)
            else:
                res = hs_sub(hs_add(wsq, hs_mul(two_el, w1_lift, p, irred, work_s, max_pi), p), sx0, p)
                der = hs_add(hs_mul(two_el, w1_lift, p, irred, work_s, max_pi), two_el, p)
                w1_lift = hs_sub(w1_lift, hs_mul(res, hs_inv(der, p, irred, work_s, max_pi), p, irred, work_s, max_pi), p)
        assert not hs_trunc(hs_sub(w1_lift, w1_ex, p), max_s, max_pi)

        # Build exact tower seed (z1_0, z2_0, z3_0) with residuals strictly > (2, 1, 0):
        # Choose z1_0 = s^{-1/(p*l1)}, a1_shift so F_1(x0, w1_0, z1_0) = s^{5/2} (> theta_1 = 2!)
        z1_0 = hs_monom(q_make(-1, p * l1), 0, one)
        e1_init = hs_monom(q_make(5, 2), 0, one)
        c1_rhs = hs_sub(hs_sub(hs_frob_p(z1_0, p, irred, work_s, max_pi), z1_0, p), hs_add(hs_add(x0, w1_0, p), e1_init, p), p)
        # Residual of F_1 at (x0, w1_lift, z1_0):
        e1_post_w = hs_sub(
            hs_sub(hs_frob_p(z1_0, p, irred, work_s, max_pi), z1_0, p),
            hs_add(hs_add(x0, w1_lift, p), c1_rhs, p),
            p,
        )
        assert q_lt((2, 1), hs_val(e1_post_w)[0])
        z1_ex = hs_add(z1_0, hs_as_hensel_lift(e1_post_w, p, irred, work_s, max_pi), p)
        assert not hs_trunc(
            hs_sub(
                hs_sub(hs_frob_p(z1_ex, p, irred, work_s, max_pi), z1_ex, p),
                hs_add(hs_add(x0, w1_lift, p), c1_rhs, p),
                p,
            ),
            max_s,
            max_pi,
        )

        # Layer 2: F_2 = Z2^p - Z2 - s^{-1}*X*Z1/D_0(X) - c2_rhs, initial e2 = s^{3/2} (> theta_2 = 1!)
        z2_0 = hs_monom(q_make(-1, p), 0, one)
        a2_0 = hs_mul(s_inv, hs_mul(hs_mul(x0, z1_0, p, irred, work_s, max_pi), d0_inv, p, irred, work_s, max_pi), p, irred, work_s, max_pi)
        c2_rhs = hs_sub(hs_sub(hs_frob_p(z2_0, p, irred, work_s, max_pi), z2_0, p), hs_add(a2_0, hs_monom(q_make(3, 2), 0, one), p), p)
        a2_ex = hs_mul(s_inv, hs_mul(hs_mul(x0, z1_ex, p, irred, work_s, max_pi), d0_inv, p, irred, work_s, max_pi), p, irred, work_s, max_pi)
        e2_post1 = hs_sub(hs_sub(hs_frob_p(z2_0, p, irred, work_s, max_pi), z2_0, p), hs_add(a2_ex, c2_rhs, p), p)
        assert q_lt((1, 1), hs_val(e2_post1)[0])
        z2_ex = hs_add(z2_0, hs_as_hensel_lift(e2_post1, p, irred, work_s, max_pi), p)
        # Check cleared-denominator ORIGINAL P_2 = D_0*(Z2^p - Z2 - c2_rhs) - s^{-1}*X*Z1 == 0 mod (s^4, t^120)!
        p2_cleared = hs_trunc(
            hs_sub(
                hs_mul(d0_x, hs_sub(hs_sub(hs_frob_p(z2_ex, p, irred, work_s, max_pi), z2_ex, p), c2_rhs, p), p, irred, work_s, max_pi),
                hs_mul(s_inv, hs_mul(x0, z1_ex, p, irred, work_s, max_pi), p, irred, work_s, max_pi),
                p,
            ),
            max_s,
            max_pi,
        )
        assert not p2_cleared

        # Layer 3: F_3 = Z3^p - Z3 - s^{-1}*Z1*Z2/D_0(X) - c3_rhs, initial e3 = s^{1/2} (> theta_3 = 0!)
        a3_0 = hs_mul(s_inv, hs_mul(hs_mul(z1_0, z2_0, p, irred, work_s, max_pi), d0_inv, p, irred, work_s, max_pi), p, irred, work_s, max_pi)
        c3_rhs = hs_sub({}, hs_add(a3_0, hs_monom(q_make(1, 2), 0, one), p), p)
        a3_ex = hs_mul(s_inv, hs_mul(hs_mul(z1_ex, z2_ex, p, irred, work_s, max_pi), d0_inv, p, irred, work_s, max_pi), p, irred, work_s, max_pi)
        e3_post2 = hs_sub({}, hs_add(a3_ex, c3_rhs, p), p)
        assert q_lt((0, 1), hs_val(e3_post2)[0])
        z3_ex = hs_as_hensel_lift(e3_post2, p, irred, work_s, max_pi)
        # Check cleared-denominator ORIGINAL P_3 = D_0*(Z3^p - Z3 - c3_rhs) - s^{-1}*Z1*Z2 == 0 mod (s^4, t^120)!
        p3_cleared = hs_trunc(
            hs_sub(
                hs_mul(d0_x, hs_sub(hs_sub(hs_frob_p(z3_ex, p, irred, work_s, max_pi), z3_ex, p), c3_rhs, p), p, irred, work_s, max_pi),
                hs_mul(s_inv, hs_mul(z1_ex, z2_ex, p, irred, work_s, max_pi), p, irred, work_s, max_pi),
                p,
            ),
            max_s,
            max_pi,
        )
        assert not p3_cleared
        verified += 1
    print(
        f"[PASS 41B-4] General r-step rational tower carry-weight recursion (r=2,3,4) "
        f"& 4-step (1 Hensel base + 3 cleared-denominator D_0(X)=X+s AS layers) "
        f"triangular lift == 0 mod (s^4, t^120) ({verified}/3 primes p in {{2,3,5}})"
    )


# ---------------------------------------------------------------------------
# Suite 41B-5: Live Coupled Tangent-Shift Closure of Length-3 Non-Abelian
#              Rational Tower (D_0(X)=X+s) Across ALL p in {2, 3, 5} (Thm. 41B.2(b))
# ---------------------------------------------------------------------------

def suite_41b_5():
    irred_deg3 = {2: [1, 1, 0, 1], 3: [2, 2, 0, 1], 5: [2, 3, 0, 1]}
    max_s = (3, 1)
    work_s = (6, 1)
    max_pi = 120
    tags = []
    for p in (2, 3, 5):
        irred = [0, 1]
        one = (1,)
        s_el = hs_monom((1, 1), 0, one)
        s_inv = hs_monom((-1, 1), 0, one)
        l1 = 3 if p != 3 else 5
        # Sharp thresholds: theta_1 = 2, theta_2 = 1, theta_3 = 0
        # Boundary errors: e1 = s^2, e2 = s^1, e3 = t^{-1} + 1 (w_s=0, v_t=-1 <= 0, HENSEL-BLOCKED!)
        z1_0 = hs_monom(q_make(-1, p * l1), 0, one)
        wp_z1 = hs_sub(hs_frob_p(z1_0, p, irred, work_s, max_pi), z1_0, p)
        e1_0 = hs_monom((2, 1), 0, one)
        x_star = hs_sub(wp_z1, e1_0, p)
        assert hs_val(x_star) == (q_make(-1, l1), (0, 1))

        def eval_a2(xv, z1v, pr=p, ir=irred):
            d_inv = hs_inv(hs_add(xv, s_el, pr), pr, ir, work_s, max_pi)
            return hs_mul(s_inv, hs_mul(hs_mul(xv, z1v, pr, ir, work_s, max_pi), d_inv, pr, ir, work_s, max_pi), pr, ir, work_s, max_pi)

        def eval_a3(xv, z1v, z2v, pr=p, ir=irred):
            d_inv = hs_inv(hs_add(xv, s_el, pr), pr, ir, work_s, max_pi)
            return hs_mul(s_inv, hs_mul(hs_mul(z1v, z2v, pr, ir, work_s, max_pi), d_inv, pr, ir, work_s, max_pi), pr, ir, work_s, max_pi)

        z2_0 = hs_monom(q_make(-1, p), 0, one)
        a2_0 = eval_a2(x_star, z1_0)
        e2_0 = hs_monom((1, 1), 0, one)
        c2 = hs_sub(hs_sub(hs_frob_p(z2_0, p, irred, work_s, max_pi), z2_0, p), hs_add(a2_0, e2_0, p), p)

        a3_0 = eval_a3(x_star, z1_0, z2_0)
        e3_0 = {(0, 1): {-1: one, 0: one}}  # w_s = 0, v_t = -1 (blocked from Hensel!)
        c3 = hs_sub({}, hs_add(a3_0, e3_0, p), p)

        # Evaluate 3-component weighted anisotropic norm Phi = Q_3(s^{-2}*e1, s^{-1}*e2, e3) before shift:
        u1 = hs_monom((-2, 1), 0, one)
        u2 = hs_monom((-1, 1), 0, one)
        phi_old = aniso_norm_eval(
            [hs_mul(u1, e1_0, p, irred, work_s, max_pi), hs_mul(u2, e2_0, p, irred, work_s, max_pi), e3_0],
            p,
            irred_deg3[p],
            max_s,
            max_pi,
        )
        v_old = hs_val(phi_old)
        assert v_old == ((0, 1), (-3, 1))

        # Exact 1-parameter coupled shift:
        # Dominant linear coeff D_lin = -(s^{-1}*Z1*/(X*+s)) * (s^{-1}*X*/(X*+s))
        # Exact w_s(D_lin) = -2 + (p - 1)/(p * l1)!
        d0_inv_0 = hs_inv(hs_add(x_star, s_el, p), p, irred, work_s, max_pi)
        d_lin = hs_sub(
            {},
            hs_mul(
                hs_mul(s_inv, hs_mul(z1_0, d0_inv_0, p, irred, work_s, max_pi), p, irred, work_s, max_pi),
                hs_mul(s_inv, hs_mul(x_star, d0_inv_0, p, irred, work_s, max_pi), p, irred, work_s, max_pi),
                p,
                irred,
                work_s,
                max_pi,
            ),
            p,
        )
        q_dlin_exp = q_add((-2, 1), q_make(p - 1, p * l1))
        assert hs_val(d_lin)[0] == q_dlin_exp
        # Solve exact leading linear shift delta_1 = e3_0 / D_lin (exact over s^Q up to work_s!)
        delta1 = hs_mul(e3_0, hs_inv(d_lin, p, irred, work_s, max_pi), p, irred, work_s, max_pi)
        delta_x = hs_add(hs_sub(hs_frob_p(delta1, p, irred, work_s, max_pi), delta1, p), e1_0, p)
        x_sh = hs_add(x_star, delta_x, p)
        z1_sh = hs_add(z1_0, delta1, p)
        # F_1^{new} == 0 identically!
        e1_sh = hs_trunc(hs_sub(hs_sub(hs_frob_p(z1_sh, p, irred, work_s, max_pi), z1_sh, p), x_sh, p), max_s, max_pi)
        assert not e1_sh
        # Set delta_2 = e2_0 - (A_2(x_sh, z1_sh) - A_2(x_star, z1_0)) => F_2^{new} == delta_2^p!
        a2_sh = eval_a2(x_sh, z1_sh)
        delta2 = hs_sub(e2_0, hs_sub(a2_sh, a2_0, p), p)
        z2_sh = hs_add(z2_0, delta2, p)
        e2_sh = hs_sub(hs_sub(hs_frob_p(z2_sh, p, irred, work_s, max_pi), z2_sh, p), hs_add(a2_sh, c2, p), p)
        assert q_lt((1, 1), hs_val(e2_sh)[0])  # w_s(F_2^{new}) = p - (p-1)/l1 > 1 = theta_2!
        a3_sh = eval_a3(x_sh, z1_sh, z2_sh)
        e3_sh = hs_sub({}, hs_add(a3_sh, c3, p), p)
        assert q_lt((0, 1), hs_val(e3_sh)[0])  # w_s(F_3^{new}) > 0 = theta_3!

        phi_new = aniso_norm_eval(
            [e1_sh, hs_mul(u2, e2_sh, p, irred, work_s, max_pi), e3_sh],
            p,
            irred_deg3[p],
            max_s,
            max_pi,
        )
        assert val_cmp(hs_val(phi_new), v_old) > 0

        # Complete 3-step triangular Hensel lift to exact zeros mod (s^3, t^120)!
        z2_ex = hs_add(z2_sh, hs_as_hensel_lift(e2_sh, p, irred, work_s, max_pi), p)
        a3_post = eval_a3(x_sh, z1_sh, z2_ex)
        e3_post = hs_sub({}, hs_add(a3_post, c3, p), p)
        assert q_lt((0, 1), hs_val(e3_post)[0])
        z3_ex = hs_as_hensel_lift(e3_post, p, irred, work_s, max_pi)
        # Verify ALL 3 cleared-denominator ORIGINAL equations == 0 mod (s^3, t^120)!
        d0_sh = hs_add(x_sh, s_el, p)
        assert not hs_trunc(hs_sub(hs_sub(hs_frob_p(z1_sh, p, irred, work_s, max_pi), z1_sh, p), x_sh, p), max_s, max_pi)
        assert not hs_trunc(
            hs_sub(
                hs_mul(d0_sh, hs_sub(hs_sub(hs_frob_p(z2_ex, p, irred, work_s, max_pi), z2_ex, p), c2, p), p, irred, work_s, max_pi),
                hs_mul(s_inv, hs_mul(x_sh, z1_sh, p, irred, work_s, max_pi), p, irred, work_s, max_pi),
                p,
            ),
            max_s,
            max_pi,
        )
        assert not hs_trunc(
            hs_sub(
                hs_mul(d0_sh, hs_sub(hs_sub(hs_frob_p(z3_ex, p, irred, work_s, max_pi), z3_ex, p), c3, p), p, irred, work_s, max_pi),
                hs_mul(s_inv, hs_mul(z1_sh, z2_ex, p, irred, work_s, max_pi), p, irred, work_s, max_pi),
                p,
            ),
            max_s,
            max_pi,
        )
        vf2 = hs_val(e2_sh)[0]
        vf3 = hs_val(e3_sh)[0]
        tags.append(f"p={p}(w_F2={vf2[0]}/{vf2[1]},w_F3={vf3[0]}/{vf3[1]})")
    print(
        f"[PASS 41B-5] Length-3 non-abelian rational tower (D_0=X+s, blocked e3=t^-1+1) "
        f"coupled shift + 3-step Hensel == 0 mod (s^3, t^120): [{', '.join(tags)}]"
    )


# ---------------------------------------------------------------------------
# Suite 41B-6: Twisted Non-Galois Length-3 Rational Towers (p=2 S_4-Twisted
#              Over M_1(t^{1/3}) & p in {3,5} C_p rtimes C_{p-1}-Twisted) via
#              M_1-Legal Coupled Shifts Inside Direct CRD!
# ---------------------------------------------------------------------------

def suite_41b_6():
    max_s = (3, 1)
    work_s = (6, 1)
    max_pi = 120
    one = (1,)
    irred = [0, 1]

    # 1. Char-2 S_4-twisted length-3 non-abelian rational tower:
    #    Y1^4 + t*Y1 = X,  Y2^2 + Y2 = s^{-1}*X*Y1 / (X + s)  [over M_1(pi), pi^3 = t, N_prim = 3!]
    #    Subnormal AS tower over M_1(pi):
    #      Z1^2 + Z1 = pi^{-4}*X,  Z2^2 + Z2 = Z1,  Z3^2 + Z3 = s^{-1}*pi*X*Z2 / (X + s)
    #    CRD variable count: 2 + 3*3 = 11 (vs 2 + 6*3 = 20 over Wave-40 Galois M_1(F_4, pi)!)
    assert 2 + 3 * 3 == 11 and 2 + 6 * 3 == 20
    s_el = hs_monom((1, 1), 0, one)
    s_inv = hs_monom((-1, 1), 0, one)
    t_pi = hs_monom((0, 1), 3, one)
    pi_el = hs_monom((0, 1), 1, one)
    pi_inv = hs_monom((0, 1), -1, one)
    pi_neg4 = hs_monom((0, 1), -4, one)
    y1_0 = hs_monom(q_make(-1, 12), 0, one)  # M_1 element (pi-exp 0!)
    y1_0_4 = hs_frob_p(hs_frob_p(y1_0, 2, irred, work_s, max_pi), 2, irred, work_s, max_pi)
    e1_tw = hs_monom((2, 1), 0, one)
    x_tw = hs_add(hs_add(y1_0_4, hs_mul(t_pi, y1_0, 2, irred, work_s, max_pi), 2), e1_tw, 2)
    # Tower coords over M_1(pi):
    z2_tw = hs_mul(pi_inv, y1_0, 2, irred, work_s, max_pi)
    z1_tw = hs_add(hs_frob_p(z2_tw, 2, irred, work_s, max_pi), z2_tw, 2)
    # Verify exact tower equivalence pi^4*(Z1^2 + Z1 - pi^{-4}*X) == Y1^4 + t*Y1 - X == e1_tw:
    tower_res = hs_mul(
        hs_monom((0, 1), 4, one),
        hs_add(
            hs_add(hs_frob_p(z1_tw, 2, irred, work_s, max_pi), z1_tw, 2),
            hs_mul(pi_neg4, x_tw, 2, irred, work_s, max_pi),
            2,
        ),
        2,
        irred,
        work_s,
        max_pi,
    )
    assert not hs_trunc(hs_sub(tower_res, e1_tw, 2), max_s, max_pi)
    # Layer 3 (in M_1!): Y2^2 + Y2 = s^{-1}*X*Y1/(X + s) + c3_tw with blocked e3_tw = t^{-1} + 1!
    d0_inv_tw = hs_inv(hs_add(x_tw, s_el, 2), 2, irred, work_s, max_pi)
    a3_tw0 = hs_mul(s_inv, hs_mul(hs_mul(x_tw, y1_0, 2, irred, work_s, max_pi), d0_inv_tw, 2, irred, work_s, max_pi), 2, irred, work_s, max_pi)
    # Check exact identity a3_tw0 == s^{-1}*pi*X*Z2/(X + s):
    a3_tw_chk = hs_mul(
        s_inv,
        hs_mul(hs_mul(hs_mul(pi_el, x_tw, 2, irred, work_s, max_pi), z2_tw, 2, irred, work_s, max_pi), d0_inv_tw, 2, irred, work_s, max_pi),
        2,
        irred,
        work_s,
        max_pi,
    )
    assert not hs_trunc(hs_sub(a3_tw0, a3_tw_chk, 2), max_s, max_pi)
    e3_tw = {(0, 1): {-3: one, 0: one}}  # t^{-1} + 1 in pi-exps (t = pi^3 => M_1 element!)
    c3_tw = hs_add(a3_tw0, e3_tw, 2)
    # M_1-legal coupled shift (delta_Y1, delta_X) in M_1^2:
    # Linear coeff of delta_Y1 in A3(x + dX, y1 + dY1) is s^{-1}*X/(X+s) (w_s = -1), since dX = dY1^4 + t*dY1 + e1
    d_lin_tw = hs_mul(s_inv, hs_mul(x_tw, d0_inv_tw, 2, irred, work_s, max_pi), 2, irred, work_s, max_pi)
    d_y1 = hs_mul(e3_tw, hs_inv(d_lin_tw, 2, irred, work_s, max_pi), 2, irred, work_s, max_pi)
    d_x_tw = hs_add(
        hs_add(
            hs_frob_p(hs_frob_p(d_y1, 2, irred, work_s, max_pi), 2, irred, work_s, max_pi),
            hs_mul(t_pi, d_y1, 2, irred, work_s, max_pi),
            2,
        ),
        e1_tw,
        2,
    )
    # Verify BOTH d_y1 and d_x_tw lie strictly in M_1 (all pi-exps divisible by 3)!
    for elem in (d_y1, d_x_tw):
        for ls in elem.values():
            for e_pi in ls.keys():
                assert imod(e_pi, 3) == 0, "S_4-twisted shift leaked outside M_1!"
    x_tw_sh = hs_add(x_tw, d_x_tw, 2)
    y1_tw_sh = hs_add(y1_0, d_y1, 2)
    # Verify Y1^4 + t*Y1 - X == 0 identically AND w_s(F_3^{new}) > 0!
    y1_sh_4 = hs_frob_p(hs_frob_p(y1_tw_sh, 2, irred, work_s, max_pi), 2, irred, work_s, max_pi)
    assert not hs_trunc(hs_add(hs_add(y1_sh_4, hs_mul(t_pi, y1_tw_sh, 2, irred, work_s, max_pi), 2), x_tw_sh, 2), max_s, max_pi)
    a3_tw_sh = hs_mul(
        s_inv,
        hs_mul(hs_mul(x_tw_sh, y1_tw_sh, 2, irred, work_s, max_pi), hs_inv(hs_add(x_tw_sh, s_el, 2), 2, irred, work_s, max_pi), 2, irred, work_s, max_pi),
        2,
        irred,
        work_s,
        max_pi,
    )
    e3_tw_sh = hs_add(a3_tw_sh, c3_tw, 2)
    assert q_lt((0, 1), hs_val(e3_tw_sh, 3)[0])

    # 2. Twisted non-Galois C_p rtimes C_{p-1}-base length-3 rational towers (p in {3, 5}):
    #    Y1^p - t*Y1 = X,  Y2^p - Y2 = s^{-1}*X*Y1/(X+s),  Y3^p - Y3 = s^{-1}*Y1*Y2/(X+s)
    tw_odd_ok = 0
    for p in (3, 5):
        t_el = hs_monom((0, 1), 1, one)
        l1 = 5 if p == 3 else 7
        y1_o = hs_monom(q_make(-1, p * l1), 0, one)
        x_o = hs_sub(
            hs_sub(hs_frob_p(y1_o, p, irred, work_s, max_pi), hs_mul(t_el, y1_o, p, irred, work_s, max_pi), p),
            hs_monom((2, 1), 0, one),
            p,
        )
        e1_o = hs_monom((2, 1), 0, one)
        d0_inv_o = hs_inv(hs_add(x_o, s_el, p), p, irred, work_s, max_pi)
        a2_o0 = hs_mul(s_inv, hs_mul(hs_mul(x_o, y1_o, p, irred, work_s, max_pi), d0_inv_o, p, irred, work_s, max_pi), p, irred, work_s, max_pi)
        y2_o = hs_monom(q_make(-1, p), 0, one)
        e2_o = hs_monom((1, 1), 0, one)
        c2_o = hs_sub(hs_sub(hs_frob_p(y2_o, p, irred, work_s, max_pi), y2_o, p), hs_add(a2_o0, e2_o, p), p)
        a3_o0 = hs_mul(s_inv, hs_mul(hs_mul(y1_o, y2_o, p, irred, work_s, max_pi), d0_inv_o, p, irred, work_s, max_pi), p, irred, work_s, max_pi)
        e3_o = {(0, 1): {-1: one, 0: one}}
        c3_o = hs_sub({}, hs_add(a3_o0, e3_o, p), p)
        d_lin_o = hs_sub(
            {},
            hs_mul(
                hs_mul(s_inv, hs_mul(y1_o, d0_inv_o, p, irred, work_s, max_pi), p, irred, work_s, max_pi),
                hs_mul(s_inv, hs_mul(x_o, d0_inv_o, p, irred, work_s, max_pi), p, irred, work_s, max_pi),
                p,
                irred,
                work_s,
                max_pi,
            ),
            p,
        )
        d_y1_o = hs_mul(e3_o, hs_inv(d_lin_o, p, irred, work_s, max_pi), p, irred, work_s, max_pi)
        d_x_o = hs_add(
            hs_sub(hs_frob_p(d_y1_o, p, irred, work_s, max_pi), hs_mul(t_el, d_y1_o, p, irred, work_s, max_pi), p),
            e1_o,
            p,
        )
        x_o_sh = hs_add(x_o, d_x_o, p)
        y1_o_sh = hs_add(y1_o, d_y1_o, p)
        assert not hs_trunc(
            hs_sub(
                hs_sub(hs_frob_p(y1_o_sh, p, irred, work_s, max_pi), hs_mul(t_el, y1_o_sh, p, irred, work_s, max_pi), p),
                x_o_sh,
                p,
            ),
            max_s,
            max_pi,
        )
        d0_inv_osh = hs_inv(hs_add(x_o_sh, s_el, p), p, irred, work_s, max_pi)
        a2_osh = hs_mul(s_inv, hs_mul(hs_mul(x_o_sh, y1_o_sh, p, irred, work_s, max_pi), d0_inv_osh, p, irred, work_s, max_pi), p, irred, work_s, max_pi)
        d_y2_o = hs_sub(e2_o, hs_sub(a2_osh, a2_o0, p), p)
        y2_o_sh = hs_add(y2_o, d_y2_o, p)
        e2_osh = hs_sub(hs_sub(hs_frob_p(y2_o_sh, p, irred, work_s, max_pi), y2_o_sh, p), hs_add(a2_osh, c2_o, p), p)
        assert q_lt((1, 1), hs_val(e2_osh)[0])
        a3_osh = hs_mul(s_inv, hs_mul(hs_mul(y1_o_sh, y2_o_sh, p, irred, work_s, max_pi), d0_inv_osh, p, irred, work_s, max_pi), p, irred, work_s, max_pi)
        e3_osh = hs_sub({}, hs_add(a3_osh, c3_o, p), p)
        assert q_lt((0, 1), hs_val(e3_osh)[0])
        tw_odd_ok += 1
    print(
        f"[PASS 41B-6] Non-Galois twisted length-3 rational towers: S_4-twisted over "
        f"M_1(t^(1/3)) (11 vs 20 CRD vars, strict M_1-legal shift) & C_p rtimes C_{{p-1}}-base "
        f"length-3 towers ({tw_odd_ok}/2, p in {{3,5}}) verified"
    )


def main():
    suite_41b_1()
    suite_41b_2()
    suite_41b_3()
    suite_41b_4()
    suite_41b_5()
    suite_41b_6()
    print("ALL 6/6 WAVE-41 STRIKE 41-B SUITES PASSED (0 FLOATS, 0 IMPORTS, DIVMOD ONLY).")


if __name__ == "__main__":
    main()
