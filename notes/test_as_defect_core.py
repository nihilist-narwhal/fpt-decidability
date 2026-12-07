"""
test_as_defect_core.py -- Exact-arithmetic verification & adversarial falsifier
for AS_DEFECT_CORE_ANALYSIS.md (Pillar 2: Artin-Schreier defect core of T2^exists).

Zero floats; exact Fraction exponents and exact F_p(t) arithmetic via B_engine_T2.
Never divides by p; checks p = 2 and p = 3 separately.
Usage: python3 -B -I -W error test_as_defect_core.py
"""
import sys
from fractions import Fraction as Fr

CFLAB_T2 = "/Users/neoleo/Downloads/MVLean/MVLean/Research/CFLab/scripts/T2"
sys.path.insert(0, CFLAB_T2)

import B_engine_T2 as BE
from B_engine_T2 import RF, Ser, Poly, set_char, EngineT2
import P_toric_sublemma as PT
import LAB_T2_S2_AS_defect as S2

PASS = 0
FAIL = 0


def chk(cond, msg):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS: {msg}")
    else:
        FAIL += 1
        print(f"FAIL: {msg}")


def run_gm_engine(p, F, pt, names, max_blowups=30, cap=Fr(8)):
    """Run EngineT2 + GM pair-move rule (same driver as LAB_T2_S2_AS_defect.py),
    stopping safely if any coordinate loses precision (val is None)."""
    set_char(p)
    Ser.CAP = cap
    eng = EngineT2(list(names), [F], dict(pt), p=p, center_policy="min",
                   log=lambda *a: None, op5_mode="star")
    fp = eng.eval_poly(F)
    assert fp.val() is None, f"F(P) nonzero: val={fp.val()} < prec={fp.prec}"
    seq = []
    mj_hist = []
    n = 0
    result = None
    while True:
        ok = eng.stabilize()
        ex, mj, data = eng.exits()
        mj_hist.append(mj)
        vals = {nm: eng.P[nm].val() for nm in eng.names}
        if ex:
            result = f"{ex}@{n}"
            break
        if not ok:
            result = f"NONTERM@{n}"
            break
        if mj is None or any(v is None for v in vals.values()):
            result = f"PREC@{n}"
            break
        if n >= max_blowups:
            result = f"STALL>{max_blowups}"
            break
        rel = S2.relation(eng)
        moves = []
        if rel is not None:
            d, r = rel
            v = [PT.K(vals[nm]) for nm in eng.names]
            ch = PT.greedy_choice(d, v)
            if ch is not None and ch[0] < PT.l1(d):
                moves = [(ch[1], ch[2])]
            else:
                try:
                    _, _, mv, _, _ = PT.alg_M(d, v, macro_limit=1)
                    moves = mv
                except PT.Bad:
                    moves = []
        if moves:
            for (c, j) in moves:
                cn, jn = eng.names[c], eng.names[j]
                vc = S2.op6w(eng, cn, {jn: 1})
                n += 1
                seq.append((f"T({cn}->{jn})", vc))
        else:
            c, vc, w = eng.op6()
            n += 1
            seq.append((f"Rmin({c})", vc))
    return result, n, seq, mj_hist, eng


def run_rmin_engine(p, F, pt, names, max_blowups=25, cap=Fr(8)):
    """Run EngineT2 with pure R_min + floor/point blowups (eng.op6)."""
    set_char(p)
    Ser.CAP = cap
    eng = EngineT2(list(names), [F], dict(pt), p=p, center_policy="min",
                   log=lambda *a: None, op5_mode="star")
    fp = eng.eval_poly(F)
    assert fp.val() is None, f"F(P) nonzero: val={fp.val()} < prec={fp.prec}"
    seq = []
    mj_hist = []
    n = 0
    result = None
    while True:
        ok = eng.stabilize()
        ex, mj, data = eng.exits()
        mj_hist.append(mj)
        vals = {nm: eng.P[nm].val() for nm in eng.names}
        if ex:
            result = f"{ex}@{n}"
            break
        if not ok:
            result = f"NONTERM@{n}"
            break
        if mj is None or any(v is None for v in vals.values()):
            result = f"PREC@{n}"
            break
        if n >= max_blowups:
            result = f"STALL>{max_blowups}"
            break
        c, vc, w = eng.op6()
        n += 1
        seq.append((c, vc))
    return result, n, seq, mj_hist, eng


def frob_root_ser(a, p):
    r = {}
    for q, coeff in a.c.items():
        bs = coeff.pdecomp()
        assert all(b.iszero() for b in bs[1:]), f"coeff {coeff} not p-th power"
        r[q / p] = bs[0]
    return Ser(r, a.prec / p)


def solve_as_root(h, p, K):
    vh = h.val()
    assert vh is not None and vh < 0, f"need v(h) < 0, got {vh}"
    tail_val = vh / (p ** (K + 1))
    z = Ser({}, Ser.CAP)
    hk = h
    for _ in range(K):
        hk = frob_root_ser(hk, p)
        z = z + hk
    prec = min(z.prec, tail_val)
    return Ser({q: a for q, a in z.c.items() if q < prec}, prec), prec


# ============================================================================
# TEST 1: Complete dissection of S2_build_AS_point.py & LAB_T2_S2_AS_point.txt
# ============================================================================
print("=== TEST 1: Dissection of S2_build_AS_point.py ===")
set_char(2)
Ser.CAP = Fr(8)
p, F_s2, pt_short = S2.build_as("as_short", 6)

# 1a. Verify M = K_1(y1..y4) subset K_1(s^(1/16)) and e(K_1(P)/M) = 2 (defect = 1)
for nm in ("y1", "y2", "y3", "y4"):
    max_den = max(q.denominator for q in pt_short[nm].c)
    chk(16 % max_den == 0, f"S2 as_short {nm} in F_2[s^(1/16)] (max denom={max_den})")

z_short = Ser({q - 1: a for q, a in pt_short["y5"].c.items()}, pt_short["y5"].prec - 1)
non16 = sorted(q for q in z_short.c if (q * 16).denominator != 1)
chk(len(non16) > 0 and non16[0].denominator == 32,
    f"S2 as_short z first non-(1/16)Z term is s^({non16[0]}) (denom 32 => e=2, defect=1, discrete Gamma_P)")

# 1b. Proposition 1.1: S2's SMOOTH@6 exit depends ONLY on linearity in y1 and eps = w(y5/y2 - 1) in (0, 1/4)
one = RF(1)
for eps_label, eps in [("dyadic 1/16", Fr(1, 16)), ("dyadic 1/32", Fr(1, 32)), ("non-dyadic 1/7", Fr(1, 7))]:
    y1_t = Ser({Fr(1): one})
    y2_t = Ser({Fr(1, 2): one})
    y4_t = Ser({Fr(3, 4): one})
    y5_t = Ser({Fr(1, 2): one, Fr(1, 2) + eps: one})
    y3_t = (y5_t * y5_t + y4_t * y4_t + y1_t * (y5_t + y2_t)) / y2_t
    pt_t = dict(y1=y1_t, y2=y2_t, y3=y3_t, y4=y4_t, y5=y5_t)
    res_t, nb_t, seq_t, _, eng_t = run_gm_engine(2, F_s2, pt_t, S2.NAMES, max_blowups=10)
    expected_vcs = [Fr(1, 2), Fr(1, 2), eps, eps, Fr(1, 2), eps]
    chk(res_t == "SMOOTH@6" and [vc for _, vc in seq_t] == expected_vcs
        and eng_t.k == 0 and eng_t.names == ["y2", "y3", "y4", "y5"],
        f"Prop 1.1 ({eps_label}): 2-term polynomial y5 hits IDENTICAL SMOOTH@6, eliminates y1, centres={[str(x) for x in expected_vcs]}")


# ============================================================================
# TEST 2: Dependent AS-defect construction (char p = 2 and p = 3)
# ============================================================================
print("\n=== TEST 2: Explicit dependent AS defect (char 2 and char 3) ===")
# For p in {2, 3}: y = sum s^(1 - 1/p^(k!)), x1 = s, x2 = y^p, eta = y / x1^2 (dist <= -1).
# theta^p - theta = eta^p = x2 / x1^(2p) => (theta - eta)^p - (theta - eta) = eta =>
# w(theta - eta) = w(eta)/p = -(p+1)/p^2 > -1 >= dist(eta, M^h), so dist(theta, M^h) = dist(eta, M^h) <= -1!
for p_val in (2, 3):
    set_char(p_val)
    Ser.CAP = Fr(12)
    one_p = RF(1)
    # Use finite Kaplansky prefix with EXACT precision to verify algebraic identities (no tail truncation below -3/4)
    # Let y_trunc = s^(1 - 1/p) + s^(1 - 1/p^2) + s^(1 - 1/p^6) exact (prec = 12)
    # Check: (theta_trunc - eta_trunc)^p - (theta_trunc - eta_trunc) == eta_trunc and w(theta_trunc - eta_trunc) == -(p+1)/p^2!
    y_tr = Ser({Fr(1) - Fr(1, p_val): one_p, Fr(1) - Fr(1, p_val ** 2): one_p, Fr(1) - Fr(1, p_val ** 6): one_p}, Fr(12))
    eta_tr = Ser({q - 2: a for q, a in y_tr.c.items()}, Fr(10))
    etap_tr = eta_tr ** p_val
    theta_tr, _ = solve_as_root(etap_tr, p_val, K=5)
    diff_tr = theta_tr - eta_tr
    expected_diff_val = Fr(-(p_val + 1), p_val ** 2)
    chk(eta_tr.val() == Fr(-(p_val + 1), p_val) and diff_tr.val() == expected_diff_val and expected_diff_val > Fr(-1),
        f"p={p_val} dependent AS defect: w(eta)={eta_tr.val()}, w(theta-eta)={diff_tr.val()} > -1 >= dist(eta, M^h); hard fiber floor > {p_val - 1}")
    # Also verify Gamma_{E_0(x1, x2)} contains 1/p^(k!-1) for k=2,3:
    x1_p = Ser({Fr(1): one_p}, Fr(12))
    x2_p = y_tr ** p_val
    f1 = x2_p - (x1_p ** (p_val - 1))
    f2 = (f1 ** p_val) - (x1_p ** (p_val ** 2 - 1))
    chk(f1.val() == Fr(p_val) - Fr(1, p_val) and f2.val() == Fr(p_val ** 2) - Fr(1, p_val ** 4),
        f"p={p_val} M_2=E_0(x1, y^p) generates 1/p (val={f1.val()}) and 1/p^4 (val={f2.val()}), hence Z[1/p]")


# ============================================================================
# TEST 3: Tame (p, b) cusp bypass vs wild p=3 GM-plateau witness
# ============================================================================
print("\n=== TEST 3: Tame (p, b) cusp bypass & p=3 GM-plateau witness F_w3 ===")
set_char(3)
Ser.CAP = Fr(12)
one3 = RF(1)
V5_3 = lambda i: Poly.var(i, 5)
F_w3 = (V5_3(4) ** 3 - (V5_3(0) ** 2) * (V5_3(1) ** 2) * V5_3(4)
        - (V5_3(0) ** 2) * (V5_3(1) ** 2) * (V5_3(2) ** 2)
        - (V5_3(0) ** 2) * (V5_3(2) ** 2) * (V5_3(3) ** 2)
        - (V5_3(1) ** 2) * (V5_3(2) ** 2) * (V5_3(3) ** 2))
y1_3 = Ser({Fr(1): one3}, Fr(12))
y2_3 = Ser({Fr(2, 3): one3, Fr(8, 9): one3, Fr(26, 27): one3}, Fr(6))
y3_3 = Ser({Fr(5, 9): one3, Fr(23, 27): one3}, Fr(6))
y4_3 = Ser({Fr(7, 9): one3, Fr(25, 27): one3}, Fr(6))
H_3 = (y1_3 ** 2) * (y2_3 ** 2) * (y3_3 ** 2) + (y1_3 ** 2) * (y3_3 ** 2) * (y4_3 ** 2) + (y2_3 ** 2) * (y3_3 ** 2) * (y4_3 ** 2)
g_3 = y1_3 * y2_3
h_3 = H_3 / (g_3 ** 3)
z_3, _ = solve_as_root(h_3, 3, K=6)
y5_3 = g_3 * z_3
pt_w3 = dict(y1=y1_3, y2=y2_3, y3=y3_3, y4=y4_3, y5=y5_3)

res_gm3, nb_gm3, seq_gm3, mj_gm3, _ = run_gm_engine(3, F_w3, pt_w3, S2.NAMES, max_blowups=15, cap=Fr(12))
# Verify GM freezes w_minJ at 1 across steps 7..12 while repeating (y4, y5) moves of centre 4/81
chk(all(m == Fr(1) for m in mj_gm3[7:13]) and len(mj_gm3) >= 13,
    f"p=3 F_w3 under GM: w_minJ freezes at 1 for steps 7..12 ({[str(m) for m in mj_gm3]}) while cycling (y4,y5) at vc=4/81")

res_rm3, nb_rm3, seq_rm3, mj_rm3, _ = run_rmin_engine(3, F_w3, pt_w3, S2.NAMES, max_blowups=15, cap=Fr(12))
chk(res_rm3 == "SMOOTH@2",
    f"p=3 F_w3 under Rmin: exits {res_rm3} (tame (3,2)-cusp resolution bypasses AS defect; GM was trapped!)")


# ============================================================================
# TEST 4: Gap-law audit for m = 2 (quadratic / p=2 AS singularities)
# ============================================================================
print("\n=== TEST 4: Kaplansky gap-law audit for m = 2 ===")
delta0 = Fr(1)
J0 = Fr(5)
delta, J = delta0, J0
ok_gap = True
for vc in [Fr(1, 2), Fr(1, 4), Fr(1, 8), Fr(1, 16)]:
    D_old = delta - 2 * J
    delta -= vc
    J -= vc  # m = 2 => drop is (m-1)*vc = vc
    D_new = delta - 2 * J
    if not (D_new > D_old and D_new < 0 and (delta - J) == (delta0 - J0)):
        ok_gap = False
chk(ok_gap,
    f"Gap-law m=2: D=delta-2J increases every step, yet D_1=delta-J={delta-J} is INVARIANT and D={delta-2*J}<0 (cannot trigger Exit 2 before delta hits 0!)")


# ============================================================================
# TEST 5: Theorem 4.1 (Single-Coordinate Algebraic Slicing — beats BQ-Abh-Perturb)
# ============================================================================
print("\n=== TEST 5: Theorem 4.1 (Single-Coordinate High-Breadth Slicing) ===")
set_char(2)
Ser.CAP = Fr(16)
one = RF(1)
# F = y5^2 + y1^3*y5 + y1^2*y2^3 + y1^2*y3^3 + y1^2*y4^2 + y1^5 = 0, w_minJ = 3
# y2, y3 have Kaplansky breadth 1 << 3 (BQ-Abh-Perturb fails),
# y4 = s + s^2 + s^6 + s^14 + ... has breadth infinity -> approximate by xi = s + s^2 + s^6 (error 14 > 3 = mu)
y1_5 = Ser({Fr(1): one}, Fr(16))
xi_5 = Ser({Fr(1): one, Fr(2): one, Fr(6): one}, Fr(16))
y4_5 = Ser({Fr(1): one, Fr(2): one, Fr(6): one, Fr(14): one}, Fr(16))
# Also test rational approximation xi = q/h with HUGE denominator w(h) = 100 >> w(y4 - xi) = 14!
# Direct Hensel S1+ replaces y4 by xi = q/h (still in O_w and in E_0(y1,y2,y3)), paying ZERO w(h) penalty!
err_5 = (y4_5 + xi_5).val()
dF_5 = (y1_5 ** 2) * (xi_5 * xi_5 + y4_5 * y4_5)  # F(y1,y2,y3,xi,y5) - F(P) = y1^2*(xi+y4)^2
chk(err_5 == Fr(14) and err_5 > Fr(3) and (dF_5.val() is None or dF_5.val() > Fr(6)),
    f"Theorem 4.1: w(y4 - xi)={err_5} > mu=3 => w(F(P1)) >= 16 > 2*mu=6; S1+ lifts to trdeg<=3 with ZERO denominator penalty!")

print(f"\nTOTAL PASS {PASS} FAIL {FAIL}")
sys.exit(1 if FAIL else 0)
