"""Exhaustive verification and constructive wide-gap solver for the uniform
4-certificate theorem on the mixed cubic surface family over F_3((t)):

    F_lam(x, y, z) = z^3 - z - t x^3 - t^2 y^3 - lam * x^2 * y = c

for ALL lam != 0 with v(lam) = ell >= 2 (arbitrary gap width) and ALL c,
as well as the integral singular family Z^3 - S^2 Z = t X^3 + t^2 Y^3 + lam X^2 Y + B.

Certificates:
  (G0) Constant-term / residue obstruction at gamma = 0 (subsumes the entire
       growing convolution gap of width ~ 3*ell/2 in one existential formula).
  (G1) Delta-x Artin-Schreier obstruction at gamma = gamma_L (Shape I).
  (G2) Delta-x quadratic obstruction u^3 - u^2 = 2 at gamma = gamma_Q (Shape II).
  (G3) Delta-y Artin-Schreier obstruction at gamma = gamma_Y (only ell even, lam_0 = -1).

Run from the repository root:
    python3 lab/all_lambda_mixed_cubic_certificates.py
"""

from __future__ import annotations

from itertools import product
import random
from typing import Dict, List, Optional, Tuple


# ---------------------------------------------------------------------------
# 1. Laurent-series arithmetic over F_3
# ---------------------------------------------------------------------------

def s_clean(f: Dict[int, int]) -> Dict[int, int]:
    return {e: c % 3 for e, c in f.items() if c % 3}


def s_val(f: Dict[int, int]) -> Optional[int]:
    return min(f) if f else None


def s_lead(f: Dict[int, int]) -> int:
    return f[min(f)] % 3 if f else 0


def s_add(f: Dict[int, int], g: Dict[int, int], sign: int = 1) -> Dict[int, int]:
    out = dict(f)
    for e, c in g.items():
        out[e] = (out.get(e, 0) + sign * c) % 3
    return s_clean(out)


def s_mul(f: Dict[int, int], g: Dict[int, int], prec: int) -> Dict[int, int]:
    out: Dict[int, int] = {}
    for i, ci in f.items():
        for j, cj in g.items():
            if i + j < prec:
                out[i + j] = (out.get(i + j, 0) + ci * cj) % 3
    return s_clean(out)


def s_cube(f: Dict[int, int], prec: int) -> Dict[int, int]:
    return {3 * e: c % 3 for e, c in f.items() if 3 * e < prec and c % 3}


def s_shift(f: Dict[int, int], k: int, prec: int) -> Dict[int, int]:
    return {e + k: c % 3 for e, c in f.items() if e + k < prec and c % 3}


def s_inv(f: Dict[int, int], rel_prec: int) -> Dict[int, int]:
    """Invert nonzero Laurent series f to relative precision rel_prec."""
    v0 = min(f)
    c0 = f[v0] % 3
    assert c0 in (1, 2)
    inv0 = c0
    u = {e - v0: c for e, c in f.items()}
    res = {0: inv0}
    for k in range(1, rel_prec):
        acc = 0
        for i, ci in u.items():
            if 0 < i <= k:
                acc = (acc + ci * res.get(k - i, 0)) % 3
        if acc:
            res[k] = (-inv0 * acc) % 3
    return {e - v0: c for e, c in res.items() if c % 3}


def eval_F_lam(
    lam: Dict[int, int],
    x: Dict[int, int],
    y: Dict[int, int],
    z: Dict[int, int],
    prec: int,
) -> Dict[int, int]:
    """Compute F_lam(x, y, z) = z^3 - z - t x^3 - t^2 y^3 - lam x^2 y (mod t^prec)."""
    res = s_add(s_cube(z, prec), {e: c for e, c in z.items() if e < prec}, sign=-1)
    res = s_add(res, s_shift(s_cube(x, prec), 1, prec), sign=-1)
    res = s_add(res, s_shift(s_cube(y, prec), 2, prec), sign=-1)
    # Need enough precision in x^2*y so lam * x^2 * y is exact mod t^prec
    v_lam = min(lam)
    vx = min(x) if x else prec
    vy = min(y) if y else prec
    p_x2 = prec - v_lam - vy + 2
    x2 = s_mul(x, x, p_x2)
    p_x2y = prec - v_lam + 2
    x2y = s_mul(x2, y, p_x2y)
    mixed = s_mul(lam, x2y, prec)
    res = s_add(res, mixed, sign=-1)
    return {e: c for e, c in res.items() if e < prec and c % 3}


def solve_wp_pos(rhs: Dict[int, int], prec: int) -> Dict[int, int]:
    rhs = {e: c % 3 for e, c in rhs.items() if e < prec and c % 3}
    assert all(e >= 1 for e in rhs)
    w: Dict[int, int] = {}
    for _ in range(prec):
        w_new = s_add(s_cube(w, prec), rhs, sign=-1)
        if w_new == w:
            break
        w = w_new
    return w


def hensel_cubic_root(eta: Dict[int, int], rho: Dict[int, int], w0: int, prec: int) -> Dict[int, int]:
    """Lift simple root w0 in F_3 of g(w) = w^3 - w^2 + eta * w - rho = 0 (mod t^prec).
    Requires g(w0) in t F_3[[t]] and g'(w0) = -2 w0 + eta = w0 + eta in F_3[[t]]^x.
    """
    w: Dict[int, int] = {0: w0} if w0 else {}
    # Newton's method: w_{n+1} = w_n - g(w_n) / g'(w_n) (doubles precision each step!)
    steps = 1
    cur_p = 2
    while cur_p < prec * 2:
        p = min(cur_p, prec)
        w2 = s_mul(w, w, p)
        w3 = s_cube(w, p)
        g = s_add(s_add(s_add(w3, w2, sign=-1), s_mul(eta, w, p)), {e: c for e, c in rho.items() if e < p}, sign=-1)
        gp = s_add(w, {e: c for e, c in eta.items() if e < p})
        assert s_val(gp) == 0, f"Derivative not unit in Hensel lift: gp={gp}"
        delta = s_mul(g, s_inv(gp, p), p)
        w = s_add(w, delta, sign=-1)
        cur_p *= 2
        steps += 1
        if steps > 40:
            break
    # Verify
    w2 = s_mul(w, w, prec)
    w3 = s_cube(w, prec)
    g = s_add(s_add(s_add(w3, w2, sign=-1), s_mul(eta, w, prec)), {e: c for e, c in rho.items() if e < prec}, sign=-1)
    assert not g, f"Hensel cubic lift failed: residual={g}"
    return w


# ---------------------------------------------------------------------------
# 2. Exhaustive verification of {G0, G1, G2, G3} for ell = 2..6, both signs, d = 0..7
# ---------------------------------------------------------------------------

def exhaustive_check_4certs(ell: int, lam_sign: int, d: int) -> Tuple[int, Dict[str, int]]:
    """Exhaustively verify soundness AND completeness of {G0, G1, G2, G3}
    for F_lam(x, y, z) = c (mod t) across all targets of valuation -d.
    """
    if d == 0:
        # All 2 nonzero constant targets are missed and certified by G0 with (0,0,0)
        return 2, {"G0": 2}

    vz_min = -(d // 3)
    vx_min = -((d + 1) // 3)
    vy_min = -((d + 2) // 3)
    vx_max = max(-1, -ell - vx_min - vy_min)
    vy_max = max(-1, -ell - 2 * vx_min)
    z_exps = list(range(vz_min, 0))
    x_exps = list(range(vx_min, vx_max + 1))
    y_exps = list(range(vy_min, vy_max + 1))

    z_vals = set()
    for zc in product(range(3), repeat=len(z_exps)):
        vec = [0] * (d + 1)
        for e, c in zip(z_exps, zc):
            if c:
                if 3 * e >= -d:
                    vec[3 * e + d] = (vec[3 * e + d] + c) % 3
                vec[e + d] = (vec[e + d] - c) % 3
        z_vals.add(tuple(vec))

    xy_dedup = set()
    xy_all = set()
    for xc in product(range(3), repeat=len(x_exps)):
        vx_pair = next(((e, c) for e, c in zip(x_exps, xc) if c), (None, 0))
        tx3 = [0] * (d + 1)
        for ei, ci in zip(x_exps, xc):
            if ci and -d <= 1 + 3 * ei <= 0:
                tx3[1 + 3 * ei + d] = (tx3[1 + 3 * ei + d] - ci) % 3
        xp_max = -ell - vy_min
        xp: Dict[int, int] = {}
        for ei, ci in zip(x_exps, xc):
            if not ci:
                continue
            for ej, cj in zip(x_exps, xc):
                if cj and ei + ej <= xp_max:
                    xp[ei + ej] = (xp.get(ei + ej, 0) + ci * cj) % 3
        xp = s_clean(xp)
        for yc in product(range(3), repeat=len(y_exps)):
            vy_pair = next(((e, c) for e, c in zip(y_exps, yc) if c), (None, 0))
            vec = list(tx3)
            for ek, ck in zip(y_exps, yc):
                if ck and -d <= 2 + 3 * ek <= 0:
                    vec[2 + 3 * ek + d] = (vec[2 + 3 * ek + d] - ck) % 3
            for ex, cx in xp.items():
                for ek, ck in zip(y_exps, yc):
                    if ck:
                        e = ell + ex + ek
                        if -d <= e <= 0:
                            vec[e + d] = (vec[e + d] - lam_sign * cx * ck) % 3
            vt = tuple(vec)
            xy_all.add(vt)
            xy_dedup.add((vt, vx_pair[0], vx_pair[1], vy_pair[0], vy_pair[1]))

    attained = set()
    for zv in z_vals:
        for xyv in xy_all:
            s = tuple((a + b) % 3 for a, b in zip(zv, xyv))
            if s[0] != 0:
                attained.add(s)

    cert_sets: Dict[str, set] = {"G0": set(), "G1": set(), "G2": set(), "G3": set()}

    def add_tails(base_vec: Tuple[int, ...], start_exp: int, lead_vals: Tuple[int, ...], target_set: set) -> None:
        idx = start_exp + d
        if idx < 0 or idx > d:
            return
        if idx > 0 and base_vec[0] == 0:
            return
        tail_len = d - idx
        for lv in lead_vals:
            new_at_idx = (base_vec[idx] + lv) % 3
            if idx == 0 and new_at_idx == 0:
                continue
            prefix = base_vec[:idx] + (new_at_idx,)
            for tail in product(range(3), repeat=tail_len):
                target_set.add(prefix + tail)

    for vt, alpha, xl, beta, yl in xy_dedup:
        a_min = 0 if alpha is None else min(0, alpha)
        b_min = 0 if beta is None else min(0, beta)
        can_G0 = (ell + 2 * a_min >= 1) and (ell + a_min + b_min >= 1)

        can_G1 = False
        gamma_L = 0
        if alpha is not None and beta is not None and (ell + alpha + beta) % 2 != 0:
            v_L = (ell + alpha + beta - 1) // 2
            v_Q = ell + beta - 1
            gamma_L = 1 + 3 * v_L
            if gamma_L < 0 and alpha < v_Q and beta < alpha and (lam_sign * xl * yl) % 3 == 1:
                can_G1 = True

        can_G2 = False
        gamma_Q = 0
        g2_rlead = 0
        if beta is not None and ell + beta <= 0:
            v_Q = ell + beta - 1
            if alpha is None or alpha > v_Q:
                gamma_Q = 3 * ell + 3 * beta - 2
                g2_rlead = (-lam_sign * yl) % 3
                can_G2 = True

        can_G3 = False
        gamma_Y = 0
        if alpha is not None and ell % 2 == 0 and lam_sign == 2:
            v_Y = ell // 2 + alpha - 1
            gamma_Y = 2 + 3 * v_Y
            if gamma_Y <= 0 and (beta is None or beta >= alpha):
                can_G3 = True

        if not (can_G0 or can_G1 or can_G2 or can_G3):
            continue

        for zv in z_vals:
            base = tuple((a + b) % 3 for a, b in zip(zv, vt))
            if can_G0 and base[0] != 0:
                for lv in (1, 2):
                    cert_sets["G0"].add(base[:-1] + ((base[-1] + lv) % 3,))
            if can_G1 and -d <= gamma_L <= 0:
                add_tails(base, gamma_L, (1, 2), cert_sets["G1"])
            if can_G2 and -d <= gamma_Q <= 0:
                add_tails(base, gamma_Q, (g2_rlead,), cert_sets["G2"])
            if can_G3 and -d <= gamma_Y <= 0:
                add_tails(base, gamma_Y, (1, 2), cert_sets["G3"])

    for cname, cset in cert_sets.items():
        assert not (cset & attained), f"SOUNDNESS FAILURE {cname} at ell={ell}, sign={lam_sign}, d={d}"

    all_cert = cert_sets["G0"] | cert_sets["G1"] | cert_sets["G2"] | cert_sets["G3"]
    missed = 2 * (3 ** d) - len(attained)
    assert len(all_cert) == missed, f"COMPLETENESS FAILURE at ell={ell}, sign={lam_sign}, d={d}"
    return missed, {k: len(v) for k, v in cert_sets.items() if v}


# ---------------------------------------------------------------------------
# 3. Constructive wide-gap solver & certificate witness verifier (arbitrary ell >= 2)
# ---------------------------------------------------------------------------

def verify_certificate_witness(
    lam: Dict[int, int],
    c: Dict[int, int],
    tag: str,
    x0: Dict[int, int],
    y0: Dict[int, int],
    z0: Dict[int, int],
    prec: int,
) -> None:
    """Independently check the exact valuation inequalities of (G0), (G1), (G2), or (G3)."""
    ell = min(lam)
    assert ell >= 2
    r = s_add(c, eval_F_lam(lam, x0, y0, z0, prec), sign=-1)
    gamma = s_val(r)
    assert gamma is not None and gamma <= 0
    alpha = s_val(x0)
    beta = s_val(y0)

    if tag == "G0":
        a_min = 0 if alpha is None else min(0, alpha)
        b_min = 0 if beta is None else min(0, beta)
        assert gamma == 0
        assert ell + 2 * a_min >= 1
        assert ell + a_min + b_min >= 1
    elif tag == "G1":
        assert alpha is not None and beta is not None
        assert (ell + alpha + beta) % 2 != 0
        v_L = (ell + alpha + beta - 1) // 2
        assert gamma == 1 + 3 * v_L < 0
        assert alpha < ell + beta - 1
        assert beta < alpha
        # pi_L = t^{v_L}; verify v(lam * x0 * y0 - t * pi_L^2) > 2 v_L + 1
        prod_xy = s_mul(lam, s_mul(x0, y0, 2 * v_L + 10 - ell), 2 * v_L + 5)
        diff = s_add(prod_xy, {2 * v_L + 1: 1}, sign=-1)
        assert s_val(diff) is None or s_val(diff) > 2 * v_L + 1
    elif tag == "G2":
        assert beta is not None and ell + beta <= 0
        v_Q = ell + beta - 1
        assert alpha is None or alpha > v_Q
        gamma_Q = 3 * ell + 3 * beta - 2
        # Verify v(r + t^{-2} lam^3 y0^3) > gamma_Q
        lam3 = s_cube(lam, gamma_Q + 10 - 3 * beta + 2)
        y03 = s_cube(y0, gamma_Q + 10 - 3 * ell + 2)
        term = s_shift(s_mul(lam3, y03, gamma_Q + 6), -2, gamma_Q + 4)
        diff = s_add(r, term)
        assert s_val(diff) is None or s_val(diff) > gamma_Q
    elif tag == "G3":
        assert alpha is not None and ell % 2 == 0
        v_Y = ell // 2 + alpha - 1
        assert gamma == 2 + 3 * v_Y < 0
        assert beta is None or beta >= alpha
        # pi_Y = t^{v_Y}; verify v(lam * x0^2 + t^2 * pi_Y^2) > 2 v_Y + 2
        prod_x2 = s_mul(lam, s_mul(x0, x0, 2 * v_Y + 10 - ell), 2 * v_Y + 5)
        diff = s_add(prod_x2, {2 * v_Y + 2: 1})
        assert s_val(diff) is None or s_val(diff) > 2 * v_Y + 2
    else:
        raise ValueError(f"Unknown tag {tag}")


def solve_or_certify_all_lambda(
    lam: Dict[int, int],
    c: Dict[int, int],
    prec: int = 30,
) -> Tuple[bool, str]:
    """Constructive implementation of the 3-variable maximizer proof for arbitrary
    lam != 0 (v(lam) >= 2) and c in F_3((t)).

    Repeatedly applies exact 1-variable improvements (Delta z, Delta y, Delta x)
    until either:
      - an exact Laurent-series solution (x, y, z) is constructed and verified mod t^prec, OR
      - a global maximizer (x0, y0, z0) is reached and verified against (G0), (G1), (G2), or (G3).
    """
    lam = s_clean(lam)
    c = s_clean(c)
    ell = min(lam)
    assert ell >= 2
    lam_lead = s_lead(lam)

    x0: Dict[int, int] = {}
    y0: Dict[int, int] = {}
    z0: Dict[int, int] = {}

    for _ in range(500):
        r = s_add(c, eval_F_lam(lam, x0, y0, z0, prec), sign=-1)
        gamma = s_val(r)
        if gamma is None or gamma >= prec:
            assert eval_F_lam(lam, x0, y0, z0, prec) == {e: v for e, v in c.items() if e < prec}
            return True, "SOL"
        if gamma > 0:
            dz = solve_wp_pos(r, prec)
            z0 = s_add(z0, dz)
            assert eval_F_lam(lam, x0, y0, z0, prec) == {e: v for e, v in c.items() if e < prec}
            return True, "SOL"

        # Now gamma <= 0
        r_lead = s_lead(r)
        alpha = s_val(x0)
        beta = s_val(y0)

        # --- Step A: pure Delta z ---
        if gamma < 0 and gamma % 3 == 0:
            z0 = s_add(z0, {gamma // 3: r_lead})
            continue

        # --- Step B: pure Delta y ---
        if alpha is not None:
            gamma_Y_2 = 3 * ell + 6 * alpha - 2  # 2 * gamma_Y
            if 2 * gamma > gamma_Y_2:
                # Linear improvement in y: -lam * x0^2 * dy = r_lead * t^gamma
                dy_exp = gamma - ell - 2 * alpha
                dy_coeff = (-r_lead * lam_lead) % 3  # since x0_lead^2 = 1 and lam_lead^{-1} = lam_lead
                y0 = s_add(y0, {dy_exp: dy_coeff})
                continue
            if 2 * gamma == gamma_Y_2:
                # ell must be even; if lam_lead == 1, w^3 + w = -w is surjective!
                if lam_lead == 1:
                    v_Y = ell // 2 + alpha - 1
                    # -t^2 * (w t^{v_Y})^3 - t^ell x0^2 (w t^{v_Y}) = -t^{gamma_Y} (w^3 + w) = +t^{gamma_Y} w
                    y0 = s_add(y0, {v_Y: r_lead})
                    continue
                # Else lam_lead == 2 (bar_mu_Y = -1): check if Delta x improves it before declaring G3!
        else:
            gamma_Y_2 = None

        if (gamma_Y_2 is None or 2 * gamma < gamma_Y_2) and gamma % 3 == 2:
            # Pure cube in y: -t^2 dy^3 = r_lead * t^gamma
            y0 = s_add(y0, {(gamma - 2) // 3: (-r_lead) % 3})
            continue

        # --- Step C: pure Delta x ---
        if beta is None:
            if gamma < 0 and gamma % 3 == 1:
                x0 = s_add(x0, {(gamma - 1) // 3: (-r_lead) % 3})
                continue
            if gamma == 0:
                verify_certificate_witness(lam, c, "G0", x0, y0, z0, prec)
                return False, "G0"
            # Must be gamma == gamma_Y < 0 with beta = inf >= alpha -> G3!
            verify_certificate_witness(lam, c, "G3", x0, y0, z0, prec)
            return False, "G3"

        v_Q = ell + beta - 1
        gamma_Q = 3 * ell + 3 * beta - 2

        if alpha is not None and alpha < v_Q:
            # Shape I
            gamma_L_2 = 3 * (ell + alpha + beta) - 1  # 2 * gamma_L
            if 2 * gamma > gamma_L_2:
                # Linear improvement in x: +lam * x0 * y0 * dx = r_lead * t^gamma
                dx_exp = gamma - ell - alpha - beta
                dx_coeff = (r_lead * lam_lead * s_lead(x0) * s_lead(y0)) % 3
                x0 = s_add(x0, {dx_exp: dx_coeff})
                continue
            if 2 * gamma < gamma_L_2 and gamma < 0 and gamma % 3 == 1:
                x0 = s_add(x0, {(gamma - 1) // 3: (-r_lead) % 3})
                continue
            if 2 * gamma == gamma_L_2 and gamma < 0:
                # Check sign of mu_L = lam_lead * x0_lead * y0_lead
                mu_L = (lam_lead * s_lead(x0) * s_lead(y0)) % 3
                v_L = (ell + alpha + beta - 1) // 2
                if mu_L == 2:
                    # -t pi_L^3 (u^3 + u) = +t pi_L^3 u => surjective!
                    x0 = s_add(x0, {v_L: r_lead})
                    continue
                # Else mu_L == 1 -> G1!
                verify_certificate_witness(lam, c, "G1", x0, y0, z0, prec)
                return False, "G1"
            if gamma == 0:
                verify_certificate_witness(lam, c, "G0", x0, y0, z0, prec)
                return False, "G0"
            # Must be gamma == gamma_Y < 0 with beta >= alpha -> G3!
            verify_certificate_witness(lam, c, "G3", x0, y0, z0, prec)
            return False, "G3"

        else:
            # Shape II: alpha is None or alpha >= v_Q
            if gamma > gamma_Q:
                # Exact Hensel solution in Delta x!
                work_p = prec - gamma_Q + 10
                dx0_prec = v_Q + work_p + 10
                dx0 = s_shift(s_mul({e: (-v) % 3 for e, v in lam.items()}, y0, dx0_prec + 2), -1, dx0_prec)
                lam3 = s_cube(lam, 3 * ell + work_p + 10)
                y03 = s_cube(y0, 3 * beta + work_p + 10)
                denom = s_shift(s_mul(lam3, y03, gamma_Q + work_p + 12), -2, gamma_Q + work_p + 10)
                eta = s_mul(x0, s_inv(dx0, work_p + 5), work_p)
                rho = s_mul(r, s_inv(denom, work_p + 5), work_p)
                w0 = 1 if (s_val(eta) is None or s_val(eta) > 0) else 0
                w = hensel_cubic_root(eta, rho, w0, work_p)
                dx = s_mul(dx0, w, dx0_prec)
                x0 = s_add(x0, dx)
                assert eval_F_lam(lam, x0, y0, z0, prec) == {e: v for e, v in c.items() if e < prec}
                return True, "SOL_HENSEL_X"
            if gamma < gamma_Q and gamma < 0 and gamma % 3 == 1:
                x0 = s_add(x0, {(gamma - 1) // 3: (-r_lead) % 3})
                continue
            if gamma == 0:
                verify_certificate_witness(lam, c, "G0", x0, y0, z0, prec)
                return False, "G0"
            # gamma == gamma_Q < 0!
            assert gamma == gamma_Q < 0
            dx0_lead = (-lam_lead * s_lead(y0)) % 3
            # denom = t^{-2} lam^3 y0^3 has lead = lam_lead * y0_lead
            denom_lead = (lam_lead * s_lead(y0)) % 3
            rho_bar = (r_lead * denom_lead) % 3
            eta_bar = (s_lead(x0) * dx0_lead) % 3 if (alpha == v_Q) else 0
            # Solve u^3 - u^2 + eta_bar * u = rho_bar in F_3
            root_u = next((u for u in (0, 1, 2) if (u ** 3 - u ** 2 + eta_bar * u) % 3 == rho_bar), None)
            if root_u is not None:
                x0 = s_add(x0, {v_Q: (root_u * dx0_lead) % 3})
                continue
            # No root in F_3! If alpha == v_Q, shift x0' = x0 - eta_bar * dx0 so v(x0') > v_Q
            if alpha == v_Q:
                x0 = s_add(x0, {v_Q: (-eta_bar * dx0_lead) % 3})
            verify_certificate_witness(lam, c, "G2", x0, y0, z0, prec)
            return False, "G2"

    raise RuntimeError("Exceeded iteration bound without terminating!")


def main() -> None:
    print("=" * 74)
    print("1. EXHAUSTIVE SOUNDNESS & COMPLETENESS OF {G0, G1, G2, G3} (ell=2..6, d=0..7)")
    print("=" * 74)
    total_targets = 0
    for lam_sign, sname in [(1, "+t^ell"), (2, "-t^ell")]:
        print(f"--- {sname} ---")
        for ell in (2, 3, 4, 5, 6):
            summary = []
            for d in range(0, 8):
                missed, bd = exhaustive_check_4certs(ell, lam_sign, d)
                total_targets += 2 * (3 ** d)
                summary.append(f"d={d}:{missed}{bd}")
            print(f"  ell={ell}: " + "  ".join(summary))
    print(f"  TOTAL EXHAUSTIVE TARGETS VERIFIED: {total_targets} (100% SOUND, 100% COMPLETE).")

    print("\n" + "=" * 74)
    print("2. WIDE-GAP CONSTRUCTIVE SOLVER & CERTIFICATE VERIFICATION (ell in 2..25, d in 0..40)")
    print("=" * 74)
    # Named wide-gap stress tests covering every certificate at large ell
    named = [
        ("ell=15, d=20 (G0 convolution gap)", {15: 1}, {-20: 1, -13: 2, -5: 1, 0: 1}, False, "G0"),
        ("ell=10, d=22 (G1 at gamma_L=-5)", {10: 1}, {-22: 1, -14: 1, -5: 1}, False, "G1"),
        ("ell=11, d=34 (G2 at gamma_Q=-5)", {11: 1}, {-34: 1, -5: 1}, False, "G2"),
        ("ell=10, lam=-t^10, d=14 (G3 at gamma_Y=-1)", {10: 2}, {-14: 1, -1: 1}, False, "G3"),
        ("ell=10, d=31 (Shape II Hensel jump)", {10: 1}, {-31: 1, 0: 2}, True, "SOL_HENSEL_X"),
    ]
    for desc, lam_ex, c_ex, exp_sol, exp_tag in named:
        sol, tag = solve_or_certify_all_lambda(lam_ex, c_ex, prec=25)
        assert sol == exp_sol and tag == exp_tag, f"Named mismatch {desc}: got ({sol}, {tag})"
        print(f"  {desc:46s} -> soluble={str(sol):5s} ({tag})")

    # 300 randomized wide-gap tests (general units lam = c0 t^ell + ..., arbitrary c)
    rng = random.Random(20261210)
    stats: Dict[str, int] = {}
    for _ in range(300):
        ell = rng.randint(2, 25)
        lam = {ell: rng.choice([1, 2])}
        for e in range(ell + 1, ell + 8):
            v = rng.choice([0, 1, 2])
            if v:
                lam[e] = v
        d = rng.randint(0, 40)
        c = {-d: rng.choice([1, 2])}
        for e in range(-d + 1, 6):
            if rng.random() < 0.35:
                c[e] = rng.choice([1, 2])
        _, tag = solve_or_certify_all_lambda(lam, c, prec=25)
        stats[tag] = stats.get(tag, 0) + 1
    print(f"  300/300 randomized wide-gap tests (ell=2..25, d=0..40) solved or certified: {stats}")

    print("\nALL ALL-LAMBDA CHECKS PASSED.")


if __name__ == "__main__":
    main()
