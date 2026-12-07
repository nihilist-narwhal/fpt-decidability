"""
lab_r2_p2_wild.py -- Round 2 Computational Discovery Lab (Front 2: p2-wild-explorer)

Stress-testing F_{key2}, F_{key2}_tilde (N=6 & N=24), 9 wild multi-monomial dependent
AS-defect 4-folds (p = 2 and p = 3, including adversarial no-exponent-1 / p|deg
witnesses W9-W12), AND @p2-slicing-m3's non-factorizable 0/90-immune boss monster
W13_H_twin3_p3 under ALL engine moves:
  - Rmin_star      : Standard R_min + (5*) Goldilocks Cartier graphing + floor weights
  - Rmin_full      : Standard R_min + (5'') full-coset Cartier graphing + floor weights
  - GM_star        : GM toric pair moves (P_toric_sublemma) + (5*)
  - min_nonexc     : Non-skeleton center (min_nonexc) + (5*)
  - point_unwt     : Global R_min unweighted point blowup (w_a = 1 for v_a >= v_c) + (5*)
  - active_pt      : Active-cone weight-1 blowup + (5*)
  - active_pair    : Active-cone 2-variable pair move + (5*)
  - active_mcap    : Active-cone m_w-capped blowup with spectator cap <= 1 + (5*)  [NEW!]
  - active_mcap_f  : Active-cone m_w-capped blowup with spectator cap <= 1 + (5'') [NEW!]
  - S5a+shear      : Nonlinear polynomial shear + Rmin_star / active_mcap
  - S5b+keyQ       : MacLane-Vaquie key-polynomial graphing (zQ = Q) + Rmin_star / active_mcap
  - S6             : Higher-codimension 3-fold slicing / Theorem 4.1 / Theorem A / Lemma S1 probe

Exact arithmetic ONLY (zero floats): Fraction exponents, exact F_p(t) via B_engine_T2.
Usage: /opt/homebrew/bin/python3 -u lab/lab_r2_p2_wild.py
"""
import signal
import sys
import time
from fractions import Fraction as Fr

CFLAB_T2 = "/Users/neoleo/Downloads/MVLean/MVLean/Research/CFLab/scripts/T2"
sys.path.insert(0, CFLAB_T2)

from B_engine_T2 import RF, Ser, Poly, set_char, EngineT2, mult0
import P_toric_sublemma as PT
import LAB_T2_S2_AS_defect as S2


class StepTimeout(Exception):
    pass


def _alarm_handler(signum, frame):
    raise StepTimeout("SIGALRM")


signal.signal(signal.SIGALRM, _alarm_handler)


# ============================================================================
# Exact Hahn-series constructors (zero floats)
# ============================================================================

def frob_root_ser(a, p):
    r = {}
    for q, coeff in a.c.items():
        bs = coeff.pdecomp()
        assert all(b.iszero() for b in bs[1:]), f"coeff {coeff} not p-th power at q={q}"
        r[q / p] = bs[0]
    return Ser(r, a.prec / p)


def solve_as_root(h, p, K=5):
    """Solve z^p - z = h in K_1((s^Q)): Frobenius roots on negative terms, Hensel on positive terms."""
    vh = h.val()
    assert vh is not None and vh < 0, f"need v(h) < 0, got {vh}"
    z = Ser({}, h.prec)
    cur = h
    for _ in range(K):
        neg_c = {q: a for q, a in cur.c.items() if q < 0}
        pos_c = {q: a for q, a in cur.c.items() if q > 0}
        assert Fr(0) not in cur.c, f"zero-valuation term {cur.c[Fr(0)]} in AS target"
        if not neg_c:
            pos_ser = Ser(pos_c, cur.prec)
            z1 = Ser({}, cur.prec)
            term = pos_ser
            for _ in range(10):
                if term.val() is None or term.val() >= cur.prec:
                    break
                z1 = z1 - term
                term = term ** p
            z = z + z1
            prec = min(z.prec, cur.prec)
            return Ser({q: a for q, a in z.c.items() if q < prec}, prec)
        neg_ser = Ser(neg_c, cur.prec)
        rt = frob_root_ser(neg_ser, p)
        z = z + rt
        cur = rt + Ser(pos_c, cur.prec)
    vrem = cur.val()
    tail_val = vrem / p if (vrem is not None and vrem < 0) else cur.prec
    prec = min(z.prec, tail_val)
    return Ser({q: a for q, a in z.c.items() if q < prec}, prec)


def kap_y(p, prec, k_max=3):
    """Exact prefix of Kaplansky series y = sum_{k=1}^{k_max} s^{1 - 1/p^{k!}}."""
    one = RF(1)
    c = {}
    fact = 1
    for k in range(1, k_max + 1):
        fact *= k
        c[Fr(1) - Fr(1, p ** fact)] = one
    return Ser(c, prec)


def solve_as_integral(u_ser, h_ser, p, K=5):
    """Solve y5^p - u^{p-1} y5 = h_ser with y5 = u * z, z^p - z = h_ser / u^p."""
    up = u_ser ** p
    target = h_ser / up
    z = solve_as_root(target, p, K=K)
    return u_ser * z


# ============================================================================
# Active leading cone & diagnostic helpers
# ============================================================================

def row0_active_vars(eng):
    if not eng.rows:
        return (None, [], [])
    E0 = eng.rows[0]
    mvals0 = [(eng.mono_val(mon), mon) for mon in E0.t if eng.mono_val(mon) is not None]
    if not mvals0:
        return (None, [], [])
    vmin0 = min(v for v, _ in mvals0)
    min_mons0 = [mon for v, mon in mvals0 if v == vmin0]
    act0 = {eng.names[i] for mon in min_mons0 for i, e in enumerate(mon) if e > 0}
    ordered = [nm for nm in eng.names if nm in act0]
    return (vmin0, min_mons0, ordered)


def max_poly_deg(eng):
    if not eng.rows:
        return 0
    return max((max((sum(mon) for mon in E.t), default=0) for E in eng.rows), default=0)


def total_poly_supp(eng):
    return sum(len(E.t) for E in eng.rows)


def max_exc_val(eng):
    vs = [eng.P[nm].val() for nm in eng.exc if nm in eng.P]
    vs = [v for v in vs if v is not None]
    return max(vs) if vs else Fr(0)


def jac_partial_vals(eng):
    if eng.k != 1:
        return {}
    E0 = eng.rows[0]
    return {nm: eng.eval_poly(E0.derivative(i)).val() for i, nm in enumerate(eng.names)}


def fmt_frac(v):
    return "inf" if v is None else str(v)


def compute_mcap_sc1(eng, c_nm, vals, act_vars, spec_cap=1):
    """
    Active-Cone m_w-Capped Blowup with Spectator Cap (active_mcap):
      1. Center c_nm = argmin of row-0 active cone (avoids irrelevant lower-val Zeno traps).
      2. Compute row-0 weighted order m_w at fixed point (avoids k>=2 linear Cartier row mw=1 collapse).
      3. Cap active/fiber weights at <= m_w - 1 (by CF_SPINE Part III Thm 2.1,
         w(dF'/dy_k) = w(dF/dy_k) + (w_k - m_w)*v_c, guaranteeing strict Jacobian drop!);
         if an inactive variable has floor(v_k/v_c) >= m_w, set w_k = 0 (full -m_w*v_c drop!).
      4. Cap inactive non-fiber spectators (e.g. y3, y4) at <= spec_cap (prevents y3^6 degree blowup).
    """
    vc = vals[c_nm]
    act_set = set(act_vars)
    fib_set = {nm for nm in eng.names if nm == "y5" or nm.startswith("z")}
    w_raw = {
        nm: (1 if nm == c_nm else (int(vals[nm] // vc) if (vals.get(nm) is not None and vals[nm] >= vc) else 0))
        for nm in eng.names
    }
    w_cur = dict(w_raw)
    E0 = eng.rows[0]
    mw = 1
    for _ in range(5):
        mw = min(sum(mon[i] * w_cur[eng.names[i]] for i in range(len(eng.names))) for mon in E0.t) if E0.t else 1
        cap_w = max(0, mw - 1) if mw >= 2 else 1
        w_next = {c_nm: 1}
        for nm in eng.names:
            if nm == c_nm:
                continue
            wr = w_raw[nm]
            if (nm not in act_set) and wr >= mw and mw >= 2:
                w_next[nm] = 0
            elif nm in act_set and wr >= 1:
                w_next[nm] = min(wr, max(1, cap_w))
            elif nm in fib_set:
                w_next[nm] = min(wr, cap_w)
            else:
                w_next[nm] = min(wr, cap_w, spec_cap)
        if w_next == w_cur:
            break
        w_cur = w_next
    return {nm: wt for nm, wt in w_cur.items() if nm != c_nm and wt > 0}, mw


# ============================================================================
# Strategy runner (exact arithmetic, hard alarm + degree/support safety caps)
# ============================================================================

def run_strategy(label, p, rows, pt, names, strategy, max_blowups=10, cap=Fr(30),
                 delta_alg=Fr(2), alarm_sec=4, deg_cap=450, supp_cap=600):
    t0 = time.time()
    set_char(p)
    Ser.CAP = cap
    op5_mode = "full" if strategy in ("Rmin_full", "active_mcap_f") else "star"
    crule = "min_nonexc" if strategy == "min_nonexc" else "min"

    eng = EngineT2(list(names), list(rows), dict(pt), p=p, center_policy=crule,
                   log=lambda *a: None, op5_mode=op5_mode, time_budget=float(alarm_sec))
    eng.cap0 = cap
    eng._wc_now = cap

    ok_res, r_val, r_prec = eng.residual_ok()
    if not ok_res:
        return dict(label=label, strategy=strategy, status=f"BAD_INIT({r_val}<{r_prec})",
                    steps=0, traj=[], first_thmA=None, first_thm41=None,
                    elapsed=time.time() - t0)

    traj = []
    status = None
    n = 0
    first_thmA = None
    first_thm41 = None

    signal.alarm(alarm_sec)
    try:
        while True:
            ok_stab = eng.stabilize()
            ok_res, r_val, r_prec = eng.residual_ok()
            if not ok_res:
                status = f"RES_DRIFT@{n}"
                break
            ex, mj, _ = eng.exits()
            vals = {nm: eng.P[nm].val() for nm in eng.names}
            vmin, min_mons, act0 = row0_active_vars(eng)
            m0 = mult0(eng.rows[0]) if eng.rows else 0
            deg_now = max_poly_deg(eng)
            supp_now = total_poly_supp(eng)
            exc_max = max_exc_val(eng)

            if mj is not None and mj < delta_alg:
                if first_thmA is None:
                    first_thmA = (n, mj, exc_max)
                if exc_max < delta_alg and first_thm41 is None:
                    first_thm41 = (n, mj, exc_max)

            entry = dict(
                step=n, k=eng.k, N=eng.N, wJ=mj, exc_max=exc_max, m0=m0,
                deg=deg_now, supp=supp_now, cone_val=vmin, cone_cnt=len(min_mons),
                move=None, vc=None,
            )
            traj.append(entry)

            if ex:
                status = f"{ex}@{n}"
                break
            if not ok_stab:
                status = f"NONTERM@{n}"
                break
            if mj is None or any(v is None for v in vals.values()):
                status = f"PREC@{n}"
                break
            if deg_now > deg_cap or supp_now > supp_cap:
                status = f"DEG_CAP@{n}(d={deg_now})"
                break
            if n >= max_blowups:
                status = f"STALL>{max_blowups}"
                break

            cands = [nm for nm in eng.names if vals[nm] is not None and vals[nm] > 0]
            if not cands:
                status = f"NO_CENTER@{n}"
                break

            if strategy == "GM_star":
                rel = S2.relation(eng)
                moves = []
                if rel is not None:
                    d_vec, _ = rel
                    v_vec = [PT.K(vals[nm]) for nm in eng.names]
                    ch = PT.greedy_choice(d_vec, v_vec)
                    if ch is not None and ch[0] < PT.l1(d_vec):
                        moves = [(ch[1], ch[2])]
                    else:
                        try:
                            _, _, mv, _, _ = PT.alg_M(d_vec, v_vec, macro_limit=1)
                            moves = mv
                        except PT.Bad:
                            moves = []
                if moves:
                    c_idx, j_idx = moves[0]
                    cn, jn = eng.names[c_idx], eng.names[j_idx]
                    vc = S2.op6w(eng, cn, {jn: 1})
                    entry["move"] = f"T({cn}->{jn})"
                    entry["vc"] = vc
                else:
                    c_nm = eng.choose_center()
                    vc = vals[c_nm]
                    eng.op6(c_nm)
                    entry["move"] = f"Rmin({c_nm})"
                    entry["vc"] = vc
                n += 1

            elif strategy == "point_unwt":
                c_nm = min(cands, key=lambda nm: (vals[nm], eng.names.index(nm)))
                vc = vals[c_nm]
                wdict = {nm: 1 for nm in cands if nm != c_nm and vals[nm] >= vc}
                if not wdict:
                    status = f"TRIV_PT@{n}"
                    break
                S2.op6w(eng, c_nm, wdict)
                entry["move"] = f"Pt({c_nm})"
                entry["vc"] = vc
                n += 1

            elif strategy in ("active_pt", "active_pair"):
                pool = [nm for nm in act0 if vals.get(nm) is not None and vals[nm] > 0]
                if len(pool) < 2:
                    pool = cands
                pool_sorted = sorted(pool, key=lambda nm: (vals[nm], eng.names.index(nm)))
                c_nm = pool_sorted[0]
                vc = vals[c_nm]
                if strategy == "active_pair":
                    j_nm = pool_sorted[1]
                    S2.op6w(eng, c_nm, {j_nm: 1})
                    entry["move"] = f"ActPair({c_nm}->{j_nm})"
                else:
                    wdict = {nm: 1 for nm in pool if nm != c_nm and vals[nm] >= vc}
                    S2.op6w(eng, c_nm, wdict)
                    entry["move"] = f"ActPt({c_nm})"
                entry["vc"] = vc
                n += 1

            elif strategy in ("active_mcap", "active_mcap_f"):
                pool = [nm for nm in act0 if vals.get(nm) is not None and vals[nm] > 0]
                if len(pool) < 2:
                    pool = cands
                c_nm = min(pool, key=lambda nm: (vals[nm], eng.names.index(nm)))
                vc = vals[c_nm]
                wdict, mw = compute_mcap_sc1(eng, c_nm, vals, pool, spec_cap=1)
                if not wdict:
                    wdict = {nm: 1 for nm in pool if nm != c_nm and vals[nm] >= vc}
                if not wdict:
                    wdict = {nm: 1 for nm in cands if nm != c_nm and vals[nm] >= vc}
                S2.op6w(eng, c_nm, wdict)
                tag = "MCapF" if strategy == "active_mcap_f" else "MCap"
                entry["move"] = f"{tag}({c_nm};mw={mw})"
                entry["vc"] = vc
                n += 1

            else:
                c_nm = eng.choose_center()
                vc = vals[c_nm]
                eng.op6(c_nm)
                entry["move"] = f"{strategy}({c_nm})"
                entry["vc"] = vc
                n += 1

    except StepTimeout:
        status = f"TIMEOUT@{n}"
    except Exception as exc:
        status = f"ERR@{n}:{type(exc).__name__}"
    finally:
        signal.alarm(0)

    return dict(
        label=label, strategy=strategy, status=status, steps=n,
        traj=traj, first_thmA=first_thmA, first_thm41=first_thm41,
        elapsed=time.time() - t0,
    )


# ============================================================================
# Non-standard move wrappers (S5a: Nonlinear Shear; S5b: Key-Poly Graphing)
# ============================================================================

def apply_var_shear(p, F, pt, names, var_name, shift_poly, cap):
    set_char(p)
    Ser.CAP = cap
    idx = names.index(var_name)
    n = len(names)
    subs = [Poly.var(i, n) for i in range(n)]
    subs[idx] = Poly.var(idx, n) + shift_poly
    F_new = Poly({}, n)
    for mon, coeff in F.t.items():
        term = Poly({(0,) * n: coeff}, n)
        for j, e in enumerate(mon):
            if e:
                term = term * (subs[j] ** e)
        F_new = F_new + term
    eng_tmp = EngineT2(list(names), [shift_poly], dict(pt), p=p, log=lambda *a: None)
    sh_val = eng_tmp.eval_poly(shift_poly)
    pt_new = dict(pt)
    pt_new[var_name] = pt[var_name] - sh_val
    return F_new, pt_new


def adjoin_key_poly(p, F, pt, names, z_name, Q_poly, cap):
    set_char(p)
    Ser.CAP = cap
    eng_tmp = EngineT2(list(names), [Q_poly], dict(pt), p=p, log=lambda *a: None)
    z_val = eng_tmp.eval_poly(Q_poly)
    new_names = list(names) + [z_name]
    n = len(new_names)
    F_ext = F.add_var()
    Q_ext = Q_poly.add_var()
    z_var = Poly.var(n - 1, n)
    row_key = z_var - Q_ext
    F_red = F_ext
    V0, V1, V4 = Poly.var(0, n), Poly.var(1, n), Poly.var(4, n)
    Qp, zp = Q_ext ** p, z_var ** p
    for pref in (V1, V1 ** 2, V1 ** 3, (V0 ** 3) * (V1 ** 3), (V0 ** 4) * (V1 ** 2)):
        for sgn in (1, -1):
            cand = F_red + pref * (Qp - zp) if sgn == 1 else F_red - pref * (Qp - zp)
            if len(cand.t) < len(F_red.t):
                F_red = cand
    cand3 = F_red + (V0 ** 2) * (Q_ext - z_var) * V4
    if len(cand3.t) < len(F_red.t):
        F_red = cand3
    pt_new = dict(pt)
    pt_new[z_name] = z_val
    return [F_red, row_key], pt_new, new_names


def probe_slicing(p, F, pt, Q_poly, cap):
    set_char(p)
    Ser.CAP = cap
    names = ["y1", "y2", "y3", "y4", "y5"]
    eng = EngineT2(list(names), [F], dict(pt), p=p, log=lambda *a: None)
    eng.cap0 = cap
    eng._wc_now = cap
    jparts = jac_partial_vals(eng)
    finite_js = [v for v in jparts.values() if v is not None]
    wJ = min(finite_js) if finite_js else None
    V = lambda i: Poly.var(i, 5)
    out = []
    for cname, fpoly in (("y2 - y1^(p-1)", V(1) - (V(0) ** (p - 1))), ("key Q", Q_poly)):
        vf = eng.eval_poly(fpoly).val()
        dfs = [eng.eval_poly(fpoly.derivative(i)).val() for i in range(5)]
        min_df = min((v for v in dfs if v is not None), default=None)
        s1m = (vf - 2 * min_df - 2 * wJ) if (vf is not None and min_df is not None and wJ is not None) else None
        out.append((cname, vf, min_df, s1m))
    return wJ, jparts, out


# ============================================================================
# 13 Wild Multi-Monomial Dependent AS-Defect 4-Fold Witnesses (W1 - W13)
# ============================================================================

def build_benchmarks():
    bms = []
    r3 = Fr(41, 29)
    r4 = Fr(54, 31)

    # --- p = 2 base helpers ---
    set_char(2)
    one = RF(1)
    V = lambda i: Poly.var(i, 5)
    Q2_p = V(1) ** 2 + V(0) ** 2 + V(0) ** 3
    Q2t_p = Q2_p + (V(2) ** 2) * (V(1) ** 2) + (V(3) ** 2) * (V(1) ** 4)

    def p2_base(cap):
        set_char(2)
        Ser.CAP = cap
        y1 = Ser({Fr(1): one}, cap)
        y2 = kap_y(2, cap, 3) ** 2
        y3 = Ser({r3: one}, cap)
        y4 = Ser({r4: one}, cap)
        q2s = y2 ** 2 + y1 ** 2 + y1 ** 3
        q2ts = q2s + (y3 ** 2) * (y2 ** 2) + (y4 ** 2) * (y2 ** 4)
        return y1, y2, y3, y4, q2s, q2ts

    # W1: F_{key2} (p=2, N=6)
    cap1 = Fr(30)
    y1, y2, y3, y4, q2s, q2ts = p2_base(cap1)
    F1 = V(4) ** 2 + (V(0) ** 6) * V(4) + V(1) * (Q2_p ** 2)
    bms.append(dict(
        name="W1_Fkey2_p2_N6", p=2, F=F1, cap=cap1, delta_alg=Fr(2), alarm=4,
        pt=dict(y1=y1, y2=y2, y3=y3, y4=y4, y5=solve_as_integral(y1 ** 6, y2 * (q2s ** 2), 2, K=5)),
        shear=("y2", V(0)), keyQ=Q2_p, desc="F_{key2} (p=2, N=6)"
    ))

    # W2a: F_{key2}_tilde (p=2, N=6, non-cylindrical)
    F2a = V(4) ** 2 + (V(0) ** 6) * V(4) + V(1) * (Q2t_p ** 2)
    bms.append(dict(
        name="W2a_Fkey2_tilde_N6", p=2, F=F2a, cap=cap1, delta_alg=Fr(2), alarm=4,
        pt=dict(y1=y1, y2=y2, y3=y3, y4=y4, y5=solve_as_integral(y1 ** 6, y2 * (q2ts ** 2), 2, K=5)),
        shear=("y2", V(0)), keyQ=Q2t_p, desc="F_{key2}_tilde (p=2, N=6, non-cylindrical)"
    ))

    # W2b: F_{key2}_tilde (p=2, N=24 > 4*(sqrt3+4), kills b4->0 slice too!)
    cap2b = Fr(68)
    y1b, y2b, y3b, y4b, _, q2tb = p2_base(cap2b)
    F2b = V(4) ** 2 + (V(0) ** 24) * V(4) + V(1) * (Q2t_p ** 2)
    bms.append(dict(
        name="W2b_Fkey2_tilde_N24", p=2, F=F2b, cap=cap2b, delta_alg=Fr(2), alarm=6,
        pt=dict(y1=y1b, y2=y2b, y3=y3b, y4=y4b, y5=solve_as_integral(y1b ** 24, y2b * (q2tb ** 2), 2, K=6)),
        shear=("y2", V(0)), keyQ=Q2t_p, desc="F_{key2}_tilde (p=2, N=24, non-cylindrical)"
    ))

    # W4: Imperfect-t Multi-Monomial Cancellation (p=2)
    cap4 = Fr(28)
    y1_4, y2_4, _, _, _, _ = p2_base(cap4)
    t_rf = RF.t(1)
    t_poly = Poly({(0, 0, 0, 0, 0): t_rf}, 5)
    y3_4 = Ser({Fr(1): t_rf, r3: one}, cap4)
    y4_4 = y2_4 + Ser({r4: one}, cap4)
    Qimp = t_poly * V(0) * (V(1) ** 2) + V(2) * (V(3) ** 2)
    F4 = V(4) ** 2 + (V(0) ** 4) * V(4) + V(1) * (Qimp ** 2)
    qimps = (y1_4.scal(t_rf)) * (y2_4 ** 2) + y3_4 * (y4_4 ** 2)
    bms.append(dict(
        name="W4_Imperfect_t_p2", p=2, F=F4, cap=cap4, delta_alg=Fr(2), alarm=3,
        pt=dict(y1=y1_4, y2=y2_4, y3=y3_4, y4=y4_4, y5=solve_as_integral(y1_4 ** 4, y2_4 * (qimps ** 2), 2, K=5)),
        shear=("y3", t_poly * V(0)), keyQ=Qimp, desc="Imperfect-t cone (p=2, u=y1^4)"
    ))

    # W5: True rr=1 Three-Kaplansky Simultaneous Low-Breadth (p=2)
    cap5 = Fr(30)
    set_char(2)
    Ser.CAP = cap5
    y1_5 = Ser({Fr(1): one}, cap5)
    b2_5 = Ser({Fr(1, 2): one, Fr(3, 4): one, Fr(63, 64): one}, cap5) ** 2
    b3_5 = Ser({Fr(1, 2): one, Fr(7, 8): one, Fr(127, 128): one}, cap5) ** 2
    b4_5 = Ser({Fr(1, 2): one, Fr(15, 16): one, Fr(255, 256): one}, cap5) ** 2
    H5 = V(1) * ((V(1) + V(2)) ** 2) * ((V(1) + V(3)) ** 2) + V(2) * ((V(2) + V(3)) ** 2) * (Q2_p ** 2)
    F5 = V(4) ** 2 + (V(0) ** 10) * V(4) + H5
    h5s = b2_5 * ((b2_5 + b3_5) ** 2) * ((b2_5 + b4_5) ** 2) + b3_5 * ((b3_5 + b4_5) ** 2) * ((b2_5 ** 2 + y1_5 ** 2 + y1_5 ** 3) ** 2)
    bms.append(dict(
        name="W5_ThreeKap_rr1_p2", p=2, F=F5, cap=cap5, delta_alg=Fr(2), alarm=4,
        pt=dict(y1=y1_5, y2=b2_5, y3=b3_5, y4=b4_5, y5=solve_as_integral(y1_5 ** 10, h5s, 2, K=5)),
        shear=("y2", V(2)), keyQ=(V(1) + V(2)) * (V(1) + V(3)), desc="rr=1 3-Kaplansky low-breadth (p=2)"
    ))

    # W7: Depth-3 Key-Polynomial Cascade F_{key3} (p=2, cylindrical core for exact trace)
    cap7 = Fr(34)
    set_char(2)
    Ser.CAP = cap7
    y1_7 = Ser({Fr(1): one}, cap7)
    y2_7 = Ser({Fr(1, 2): one, Fr(3, 4): one, Fr(15, 16): one, Fr(255, 256): one}, cap7) ** 2
    y3_7 = Ser({r3: one}, cap7)
    y4_7 = Ser({r4: one}, cap7)
    Q1_7 = V(1) + V(0)
    Q2_7 = (Q1_7 ** 2) + (V(0) ** 3)
    Q3_7 = (Q2_7 ** 2) + (V(0) ** 6) * Q1_7
    F7 = V(4) ** 2 + (V(0) ** 14) * V(4) + V(1) * (Q3_7 ** 2)
    q1_7s = y2_7 + y1_7
    q2_7s = (q1_7s ** 2) + (y1_7 ** 3)
    q3_7s = (q2_7s ** 2) + (y1_7 ** 6) * q1_7s
    bms.append(dict(
        name="W7_Key3_Cascade_p2", p=2, F=F7, cap=cap7, delta_alg=Fr(2), alarm=4,
        pt=dict(y1=y1_7, y2=y2_7, y3=y3_7, y4=y4_7, y5=solve_as_integral(y1_7 ** 14, y2_7 * (q3_7s ** 2), 2, K=4)),
        shear=("y2", V(0)), keyQ=Q3_7, desc="Depth-3 key-poly cascade F_{key3} (p=2, N=14)"
    ))

    # W8: Cross-Coupled Linear Term u = y1^2 * Q2_tilde (p=2)
    F8 = V(4) ** 2 + (V(0) ** 2) * Q2t_p * V(4) + V(1) * (Q2t_p ** 2)
    bms.append(dict(
        name="W8_CrossCoupled_uQ2", p=2, F=F8, cap=cap1, delta_alg=Fr(2), alarm=5,
        pt=dict(y1=y1, y2=y2, y3=y3, y4=y4, y5=solve_as_integral((y1 ** 2) * q2ts, y2 * (q2ts ** 2), 2, K=5)),
        shear=("y2", V(0)), keyQ=Q2t_p, desc="Cross-coupled u = y1^2 * Q2_tilde (p=2)"
    ))

    # W9: ADVERSARIAL No-Exp-1 at p = 2: y5^2 + y1^10 y5 + y2^3 * Q2^2
    cap9 = Fr(38)
    y1_9, y2_9, y3_9, y4_9, q2_9s, _ = p2_base(cap9)
    F9 = V(4) ** 2 + (V(0) ** 10) * V(4) + (V(1) ** 3) * (Q2_p ** 2)
    bms.append(dict(
        name="W9_NoExp1_y2cubed_p2", p=2, F=F9, cap=cap9, delta_alg=Fr(2), alarm=5,
        pt=dict(y1=y1_9, y2=y2_9, y3=y3_9, y4=y4_9, y5=solve_as_integral(y1_9 ** 10, (y2_9 ** 3) * (q2_9s ** 2), 2, K=6)),
        shear=("y2", V(0)), keyQ=Q2_p, desc="ADVERSARIAL No-Exp-1 (p=2): y5^2 + y1^10 y5 + y2^3 Q2^2"
    ))

    # W10: ADVERSARIAL Even-Total-Degree + No-Exp-1 at p = 2: y5^2 + y1^12 y5 + y1^3 y2^3 * Q2^2
    F10 = V(4) ** 2 + (V(0) ** 12) * V(4) + (V(0) ** 3) * (V(1) ** 3) * (Q2_p ** 2)
    bms.append(dict(
        name="W10_EvenTot_NoExp1_p2", p=2, F=F10, cap=cap9, delta_alg=Fr(2), alarm=6,
        pt=dict(y1=y1_9, y2=y2_9, y3=y3_9, y4=y4_9, y5=solve_as_integral(y1_9 ** 12, (y1_9 ** 3) * (y2_9 ** 3) * (q2_9s ** 2), 2, K=6)),
        shear=("y2", V(0)), keyQ=Q2_p, desc="ADVERSARIAL Even-deg + No-Exp-1 (p=2): y5^2 + y1^12 y5 + y1^3 y2^3 Q2^2"
    ))

    # --- p = 3 suite: W3, W6, W11, W12, AND W13_H_twin3_p3 ---
    set_char(3)
    cap3 = Fr(38)
    Ser.CAP = cap3
    one3 = RF(1)
    V3 = lambda i: Poly.var(i, 5)
    y1_3 = Ser({Fr(1): one3}, cap3)
    yk_3 = kap_y(3, cap3, 3)
    y2_3 = yk_3 ** 3
    y3_3 = Ser({r3: one3}, cap3)
    y4_3 = Ser({r4: one3}, cap3)
    Q1_3 = V3(1) - (V3(0) ** 2)
    Q2_3 = V3(1) ** 3 - V3(0) ** 6 - V3(0) ** 8
    Q2t_3 = Q2_3 + (V3(2) ** 3) * (V3(1) ** 3) + (V3(3) ** 3) * (V3(1) ** 6)
    q1_3s = y2_3 - (y1_3 ** 2)
    q2_3s = y2_3 ** 3 - y1_3 ** 6 - y1_3 ** 8
    q2t_3s = q2_3s + (y3_3 ** 3) * (y2_3 ** 3) + (y4_3 ** 3) * (y2_3 ** 6)

    # W3: F_{key2} at p = 3 (cylindrical core for full SMOOTH@5 trace)
    F3 = V3(4) ** 3 - (V3(0) ** 20) * V3(4) - V3(1) * (Q2_3 ** 3)
    bms.append(dict(
        name="W3_Fkey2_p3_N10", p=3, F=F3, cap=cap3, delta_alg=Fr(3), alarm=8,
        pt=dict(y1=y1_3, y2=y2_3, y3=y3_3, y4=y4_3, y5=solve_as_integral(y1_3 ** 10, y2_3 * (q2_3s ** 3), 3, K=3)),
        shear=("y2", V3(0) ** 2), keyQ=Q2_3, desc="F_{key2} (p=3, N=10): y5^3 - y1^20 y5 - y2 Q2^3"
    ))

    # W6: Symmetric Nonlinear Wild Dependent AS 4-Fold at p = 3
    cap6 = Fr(45)
    Ser.CAP = cap6
    y1_6 = Ser({Fr(1): one3}, cap6)
    yk_6 = kap_y(3, cap6, 3)
    b2_6 = yk_6 ** 3
    b3_6 = (yk_6 + Ser({r3: one3}, cap6)) ** 3
    b4_6 = (yk_6 + Ser({r4: one3}, cap6)) ** 3
    Qa_p = V3(1) ** 3 - V3(0) ** 6 - V3(0) ** 8
    Qb_p = V3(2) ** 3 - V3(0) ** 6 - V3(0) ** 8
    F6 = V3(4) ** 3 - (V3(0) ** 24) * V3(4) - (V3(1) * (Qa_p ** 3) + V3(2) * (Qb_p ** 3) + V3(3) * ((Qa_p - Qb_p) ** 3))
    qa_s = b2_6 ** 3 - y1_6 ** 6 - y1_6 ** 8
    qb_s = b3_6 ** 3 - y1_6 ** 6 - y1_6 ** 8
    h6_s = b2_6 * (qa_s ** 3) + b3_6 * (qb_s ** 3) + b4_6 * ((qa_s - qb_s) ** 3)
    bms.append(dict(
        name="W6_Symmetric_Wild_p3", p=3, F=F6, cap=cap6, delta_alg=Fr(3), alarm=11,
        pt=dict(y1=y1_6, y2=b2_6, y3=b3_6, y4=b4_6, y5=solve_as_integral(y1_6 ** 12, h6_s, 3, K=4)),
        shear=("y2", V3(0) ** 2), keyQ=Qa_p, desc="Symmetric nonlinear wild (p=3, N=12)"
    ))

    # W11: ADVERSARIAL No-Exp-1 at p = 3: y5^3 - y1^22 y5 - y2^2 * Q2^3
    Ser.CAP = cap3
    F11 = V3(4) ** 3 - (V3(0) ** 22) * V3(4) - (V3(1) ** 2) * (Q2_3 ** 3)
    bms.append(dict(
        name="W11_NoExp1_y2sq_p3", p=3, F=F11, cap=cap3, delta_alg=Fr(3), alarm=8,
        pt=dict(y1=y1_3, y2=y2_3, y3=y3_3, y4=y4_3, y5=solve_as_integral(y1_3 ** 11, (y2_3 ** 2) * (q2_3s ** 3), 3, K=3)),
        shear=("y2", V3(0) ** 2), keyQ=Q2_3, desc="ADVERSARIAL No-Exp-1 (p=3): y5^3 - y1^22 y5 - y2^2 Q2^3"
    ))

    # W12: ADVERSARIAL 3|deg + No-Exp-1 (non-cylindrical!) at p = 3: y5^3 - y1^24 y5 - y1^4 y2^2 * Q2_tilde^3
    F12 = V3(4) ** 3 - (V3(0) ** 24) * V3(4) - (V3(0) ** 4) * (V3(1) ** 2) * (Q2t_3 ** 3)
    bms.append(dict(
        name="W12_Div3Tot_NoExp1_p3", p=3, F=F12, cap=cap3, delta_alg=Fr(3), alarm=4,
        pt=dict(y1=y1_3, y2=y2_3, y3=y3_3, y4=y4_3, y5=solve_as_integral(y1_3 ** 12, (y1_3 ** 4) * (y2_3 ** 2) * (q2t_3s ** 3), 3, K=3)),
        shear=("y2", V3(0) ** 2), keyQ=Q2t_3, desc="ADVERSARIAL 3|deg + No-Exp-1 (p=3, non-cylindrical)"
    ))

    # W13: @p2-slicing-m3's 0/90-IMMUNE Non-Factorizable Twin Boss H_{twin3} (p = 3)
    # y5^3 - y1^20 y5 = y2 * Q2^3 + y2^2 * (y1^3 * (y2 - y1^2)^2)^3
    A2_3 = (V3(0) ** 3) * (Q1_3 ** 2)
    a2_3s = (y1_3 ** 3) * (q1_3s ** 2)
    F13 = V3(4) ** 3 - (V3(0) ** 20) * V3(4) - V3(1) * (Q2_3 ** 3) - (V3(1) ** 2) * (A2_3 ** 3)
    h13s = y2_3 * (q2_3s ** 3) + (y2_3 ** 2) * (a2_3s ** 3)
    bms.append(dict(
        name="W13_H_twin3_Boss_p3", p=3, F=F13, cap=cap3, delta_alg=Fr(3), alarm=16,
        pt=dict(y1=y1_3, y2=y2_3, y3=y3_3, y4=y4_3, y5=solve_as_integral(y1_3 ** 10, h13s, 3, K=3)),
        shear=("y2", V3(0) ** 2), keyQ=Q2_3, desc="Cross-front 0/90 Boss H_{twin3} (p=3): y2 Q2^3 + y2^2 (y1^3 Q1^2)^3"
    ))

    return bms


def main():
    t_start = time.time()
    names = ["y1", "y2", "y3", "y4", "y5"]
    bms = build_benchmarks()
    strats = ["Rmin_star", "Rmin_full", "GM_star", "point_unwt", "active_pt", "active_mcap", "active_mcap_f"]

    print("=" * 110)
    print("ROUND 2 LAB FRONT 2: 13 WILD DEPENDENT AS-DEFECT 4-FOLDS (W1-W13) x FULL ENGINE SUITE")
    print("=" * 110)

    matrix = []
    for bm in bms:
        print(f"\n### {bm['name']}  (p={bm['p']}, delta_alg={bm['delta_alg']}) -- {bm['desc']}")
        wJ0, jp0, s6 = probe_slicing(bm["p"], bm["F"], bm["pt"], bm["keyQ"], bm["cap"])
        print(f"    Init w_minJ={fmt_frac(wJ0)}  partials={{ {', '.join(f'{k}:{fmt_frac(v)}' for k,v in jp0.items() if v is not None)} }}")
        for cname, vf, mdf, s1m in s6:
            print(f"    [S6 '{cname}']: w(f)={fmt_frac(vf)}, min_df={fmt_frac(mdf)}, S1_margin={fmt_frac(s1m)}")

        rmap = {}
        for st in strats:
            asec = bm["alarm"] if st in ("active_mcap", "active_mcap_f") else 3
            res = run_strategy(bm["name"], bm["p"], [bm["F"]], bm["pt"], names,
                               st, max_blowups=10, cap=bm["cap"],
                               delta_alg=bm["delta_alg"], alarm_sec=asec)
            rmap[st] = res["status"]
            if res["first_thmA"] and not res["status"].startswith(("SMOOTH", "EXIT2")):
                rmap[st] += f"[A@{res['first_thmA'][0]}]"
            wseq = [fmt_frac(t["wJ"]) for t in res["traj"]]
            mvs = [f"{t['move']}@{fmt_frac(t['vc'])}" for t in res["traj"] if t["move"]][:6]
            print(f"    [{st:13s}] -> {res['status']:20s} ({res['elapsed']:.2f}s) ThmA={res['first_thmA']}")
            print(f"       wJ: {' -> '.join(wseq[:9])} | mv: {', '.join(mvs)}")

        # S5b: Key-Polynomial Graphing + Rmin_star (verified killer on W7_Key3_Cascade_p2!)
        rows_k, pt_k, names_k = adjoin_key_poly(bm["p"], bm["F"], bm["pt"], names, "zQ", bm["keyQ"], bm["cap"])
        res_k = run_strategy(bm["name"], bm["p"], rows_k, pt_k, names_k,
                             "Rmin_star", max_blowups=8, cap=bm["cap"],
                             delta_alg=bm["delta_alg"], alarm_sec=3)
        ktag = res_k["status"]
        if res_k["first_thmA"] and not ktag.startswith(("SMOOTH", "EXIT2")):
            ktag += f"[A@{res_k['first_thmA'][0]}]"
        rmap["kQ/Rmin"] = ktag
        wseq = [fmt_frac(t["wJ"]) for t in res_k["traj"]]
        print(f"    [S5b/kQ+Rmin  ] -> {res_k['status']:20s} ({res_k['elapsed']:.2f}s) ThmA={res_k['first_thmA']} | wJ: {' -> '.join(wseq[:8])}")

        matrix.append((bm["name"], rmap))

    print("\n" + "=" * 132)
    print("MASTER COMPARISON MATRIX (13 Wild Dependent AS-Defect 4-Folds x Engine Strategies)")
    print("=" * 132)
    cols = ["Rmin_star", "Rmin_full", "GM_star", "point_unwt", "active_pt", "active_mcap", "active_mcap_f", "kQ/Rmin"]
    hdr = f"{'Witness':22s} | " + " | ".join(f"{c[:12]:12s}" for c in cols)
    print(hdr)
    print("-" * len(hdr))
    for wname, rmap in matrix:
        print(f"{wname:22s} | " + " | ".join(f"{rmap.get(c, '-')[:12]:12s}" for c in cols))
    print(f"\nTOTAL WALL TIME: {time.time() - t_start:.2f}s (EXIT=0)")


if __name__ == "__main__":
    main()
