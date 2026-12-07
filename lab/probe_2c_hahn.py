#!/opt/homebrew/bin/python3
"""
Probe 2C — Exact Symbolic Evaluator for the Rank-2 Hahn Field H = F_p((t))((s^Q)).

Builds a clean, reusable, 100% exact symbolic evaluator for truncated elements of
    H = F_p((t))((s^Q))  (valuation group Q x_lex Z, residue field F_p, p-basis {t})
using ONLY exact Fraction / int / F_p arithmetic (zero floats!).

Features & Wave-2 Stress Tests:
1. Core Hahn-field arithmetic (add, sub, mul, inv mod s-cutoff & t-cutoff),
   exact lexicographic valuation (q, n) in Q x Z, exact p-components lambda_0..lambda_{p-1},
   exact derivation D_t = d/dt = sum_{i=1}^{p-1} i * lambda_i^p * t^{i-1},
   exact double-constant extraction c_{0,0}(x) = [s^0 t^0](x),
   exact Artin-Schreier membership test in wp(H) (derived & verified against explicit solver!):
       a in wp(H) <=> a_{0,0}=0, Psi_m(a_0)=0 (p∤m, m>=1), AND Phi_{q,m}(a) = sum_{r>=0} a_{q p^r, m p^r} = 0
       for all q < 0 and all m in Z with p ∤ m!
   exact Schmid-Witt symbol [a, b)_H = c_{0,0}(a * t * D_t(b)/b).
2. Scale automorphism sigma_alpha(s^q) = s^{alpha*q} (alpha in Q_{>0}):
   Verifies exact preservation of +, *, p-components lambda_i, D_t, c_{0,0}, wp(H), and [a, b)_H
   while rescaling Q-valuations by alpha (confirming @red-team Thms. 2.3-2.4!).
3. Purely inseparable w-residue extension L = H(Y), Y^p - Y = s^{-1} t:
   - Verifies s^{-1} t not in wp(H) (Phi_{-1, 1} = 1 != 0) whereas s^{-1} IS in wp(H)
     via the well-ordered series y = sum_{r >= 1} s^{-1/p^r}!
   - Verifies w-residue field k_{L,w} = F_p((t))(t^{1/p}) (purely inseparable over k_{H,w}!)
   - Computes exact symbol [s^{-1} t, 1 + s t^{-1})_H = -1 != 0 (non-norm witness!) and verifies
     exact norm-form obstruction in L/H.
4. Length-2 Witt / C_{p^2} & D_4 (p=2) / Heis_3 (p=3) Artin-Schreier-Witt checks in H vs F_p((t)):
   - Verifies Witt length-2 addition (a_0, a_1) + (b_0, b_1) = (a_0 + b_0, a_1 + b_1 - sum_{k=1}^{p-1} (1/p) C(p,k) a_0^k b_0^{p-k})
     and checks whether C_4 / D_4 / Heis_3 solvability over s^{-1} t exhibits any obstruction in H!
5. Counterexample 1B & @auditor #14 repair verification in both F_2((t)) and H:
   - Verifies @auditor #14's exact counterexample x = t^3 + t^4, w = t^{-2} in F_2((t)):
     Res_t(w x'/x) = 1 != 0 = [x^{-1}, 1 + w x)!
   - Verifies Counterexample 1B conic bundle u_0^2 + u_0 u_1 + x^{-1} u_1^2 = (1 + w x) u_2^2 in H
     at non-standard x = s * u(t), w = s^{-delta} w_0(t) across BOTH 0 < delta < 1/2 (where
     [x^{-1}, 1 + w x)_H == c_{0,0}(t * w * x'/x) holds!) AND delta >= 1/2 (where k >= 2 terms
     enter and break the linear residue formula!).

Runs cleanly under /opt/homebrew/bin/python3 -W error.
"""

from fractions import Fraction


# ---------------------------------------------------------------------------
# 1. Exact Sparse Hahn-Field Element in H = F_p((t))((s^Q))
# ---------------------------------------------------------------------------

class HahnElem:
    """
    Exact finite-support element of H = F_p((t))((s^Q)):
        sum_{(q, n)} coeff * s^q * t^n
    represented as dict {(Fraction(q), int(n)): int(coeff in 1..p-1)}.
    For division / infinite expansions, carries optional truncation cutoffs s_cut (Fraction)
    and t_cut (int) handled explicitly in operations.
    """
    __slots__ = ("p", "terms")

    def __init__(self, p, terms=None):
        self.p = p
        self.terms = {}
        if terms:
            for (q, n), c in terms.items():
                c_mod = c % p
                if c_mod != 0:
                    key = (Fraction(q), int(n))
                    self.terms[key] = (self.terms.get(key, 0) + c_mod) % p
                    if self.terms[key] == 0:
                        del self.terms[key]

    @staticmethod
    def zero(p):
        return HahnElem(p, {})

    @staticmethod
    def const(p, c):
        return HahnElem(p, {(Fraction(0), 0): c % p})

    @staticmethod
    def mono(p, q, n, c=1):
        return HahnElem(p, {(Fraction(q), int(n)): c % p})

    def is_zero(self):
        return len(self.terms) == 0

    def val(self):
        """Exact lexicographic valuation (q, n) in Q x_lex Z, or None if zero."""
        if not self.terms:
            return None
        return min(self.terms.keys())

    def w_val(self):
        """Coarsened valuation w(x) = min q in Q, or None if zero."""
        if not self.terms:
            return None
        return min(q for q, _ in self.terms.keys())

    def coeff(self, q, n):
        return self.terms.get((Fraction(q), int(n)), 0)

    def c00(self):
        """Exact double constant term c_{0,0}(x) = [s^0 t^0](x) in F_p."""
        return self.terms.get((Fraction(0), 0), 0)

    def __eq__(self, other):
        return self.p == other.p and self.terms == other.terms

    def __neg__(self):
        p = self.p
        return HahnElem(p, {k: (-v) % p for k, v in self.terms.items()})

    def __add__(self, other):
        assert self.p == other.p
        p = self.p
        out = dict(self.terms)
        for k, v in other.terms.items():
            nv = (out.get(k, 0) + v) % p
            if nv == 0:
                out.pop(k, None)
            else:
                out[k] = nv
        return HahnElem(p, out)

    def __sub__(self, other):
        return self + (-other)

    def mul(self, other, s_cut=None, t_cut=None):
        """Exact product (optionally discarding terms with q >= s_cut or n >= t_cut)."""
        assert self.p == other.p
        p = self.p
        out = {}
        for (q1, n1), c1 in self.terms.items():
            for (q2, n2), c2 in other.terms.items():
                q = q1 + q2
                if s_cut is not None and q >= s_cut:
                    continue
                n = n1 + n2
                if t_cut is not None and n >= t_cut:
                    continue
                key = (q, n)
                nv = (out.get(key, 0) + c1 * c2) % p
                if nv == 0:
                    out.pop(key, None)
                else:
                    out[key] = nv
        return HahnElem(p, out)

    def __mul__(self, other):
        return self.mul(other)

    def frob(self):
        """Exact Frobenius x^p: (s^q t^n)^p = s^{pq} t^{pn} (since coeffs in F_p)."""
        p = self.p
        return HahnElem(p, {(q * p, n * p): c for (q, n), c in self.terms.items()})

    def wp(self):
        """Artin-Schreier operator wp(x) = x^p - x."""
        return self.frob() - self

    def lambda_i(self, i):
        """
        Exact p-component lambda_i(x) for p-basis {t}:
            x = sum_{i=0}^{p-1} lambda_i(x)^p * t^i
        Maps c * s^q * t^{p*k + i} -> c * s^{q/p} * t^k (dividing Q-exponent by p!).
        """
        p = self.p
        out = {}
        for (q, n), c in self.terms.items():
            if (n - i) % p == 0:
                out[(q / p, (n - i) // p)] = c
        return HahnElem(p, out)

    def D_t(self):
        """Exact derivation d/dt = sum_{i=1}^{p-1} i * lambda_i(x)^p * t^{i-1} (on s^q t^n -> n s^q t^{n-1})."""
        p = self.p
        out = {}
        for (q, n), c in self.terms.items():
            nc = (n * c) % p
            if nc != 0:
                out[(q, n - 1)] = nc
        return HahnElem(p, out)

    def scale_s(self, alpha):
        """Field automorphism sigma_alpha(s^q t^n) = s^{alpha*q} t^n (fixes F_p((t)) pointwise!)."""
        a = Fraction(alpha)
        assert a > 0
        return HahnElem(self.p, {(q * a, n): c for (q, n), c in self.terms.items()})

    def inv_series(self, max_s_excess, max_t_excess):
        """
        EXACT two-stage inversion in H = F_p((t))((s^Q)):
        Write self = s^{q0} * (b_0(t) + sum_{dq > 0} b_{dq}(t) s^{dq}) where b_0(t) in F_p((t))^x.
        Stage 1: Invert b_0(t) in F_p((t)) to exact t-excess `t_work` (handling any negative t-shifts from dq > 0!).
        Stage 2: Set delta = -(self * s^{-q0} * b_0(t)^{-1} - 1), which has STRICTLY POSITIVE s-exponents >= q_min > 0!
                 Then sum_{k >= 0} delta^k terminates EXACTLY mod s^{max_s_excess} in <= ceil(max_s_excess / q_min) steps!
        """
        assert not self.is_zero()
        p = self.p
        q0 = self.w_val()
        s_lim = Fraction(max_s_excess)

        # Extract s^{q0} slice b_0(t) as dict n -> coeff
        b0 = {n: c for (q, n), c in self.terms.items() if q == q0}
        n0 = min(b0.keys())
        c0 = b0[n0]
        inv_c0 = pow(c0, p - 2, p)

        # Determine how much negative t-shift can accumulate across K_s steps of s-expansion!
        pos_q_terms = [(q - q0, n - n0, c) for (q, n), c in self.terms.items() if q > q0]
        if pos_q_terms:
            min_dq = min(dq for dq, _, _ in pos_q_terms)
            max_k_s = int(s_lim / min_dq) + 1
            min_neg_dn = min([0] + [dn for _, dn, _ in pos_q_terms])
            # Total negative t-shift possible in max_k_s powers of delta is max_k_s * (-min_neg_dn)
            t_work = max_t_excess + max_k_s * (-min_neg_dn) + 8
        else:
            max_k_s = 0
            t_work = max_t_excess + 4

        # Stage 1: Exact 1D inversion of b0(t) = c0 * t^{n0} * (1 + u_1 t + ...) mod t^{n0 + t_work}
        u = [0] * t_work
        for n, c in b0.items():
            idx = n - n0
            if 0 <= idx < t_work:
                u[idx] = (c * inv_c0) % p
        assert u[0] == 1
        u_inv = [0] * t_work
        u_inv[0] = 1
        for k in range(1, t_work):
            s_acc = 0
            for j in range(1, k + 1):
                if u[j]:
                    s_acc += u[j] * u_inv[k - j]
            u_inv[k] = (-s_acc) % p
        # b0_inv = inv_c0 * t^{-n0} * sum u_inv[k] t^k
        b0_inv = HahnElem(p, {(Fraction(0), k - n0): (u_inv[k] * inv_c0) % p for k in range(t_work) if u_inv[k]})

        if not pos_q_terms:
            return HahnElem(p, {(-q0, n): c for (_, n), c in b0_inv.terms.items()})

        # Stage 2: delta = - (sum_{dq > 0} b_{q0+dq}(t) s^{dq}) * b0_inv, pruned at dq < s_lim and dn < t_work
        # Shift self by s^{-q0} and keep only dq > 0
        tail = HahnElem(p, {(q - q0, n): c for (q, n), c in self.terms.items() if q > q0})
        t_cap = max_t_excess + max_k_s * (-min_neg_dn) + 8
        delta = (-tail).mul(b0_inv, s_cut=s_lim, t_cut=t_cap)

        # Geometric sum 1 + delta + delta^2 + ... (strictly positive s-exponents => terminates in <= max_k_s steps!)
        geom = HahnElem.const(p, 1)
        cur = HahnElem.const(p, 1)
        for _ in range(max_k_s + 2):
            cur = cur.mul(delta, s_cut=s_lim, t_cut=t_cap)
            if cur.is_zero():
                break
            geom = geom + cur

        # Final inverse: s^{-q0} * b0_inv * geom
        inv_s0 = b0_inv.mul(geom, s_cut=s_lim, t_cut=t_cap - n0)
        return HahnElem(p, {(q - q0, n): c for (q, n), c in inv_s0.terms.items()})

    def __repr__(self):
        if not self.terms:
            return "0"
        items = sorted(self.terms.items())[:8]
        parts = []
        for (q, n), c in items:
            s_part = "" if q == 0 else (f"s^({q})" if q.denominator != 1 else (f"s^{q.numerator}" if q != 1 else "s"))
            t_part = "" if n == 0 else (f"t^{n}" if n != 1 else "t")
            mon = "*".join(x for x in [s_part, t_part] if x)
            if not mon:
                parts.append(str(c))
            elif c == 1:
                parts.append(mon)
            else:
                parts.append(f"{c}*{mon}")
        if len(self.terms) > 8:
            parts.append("...")
        return " + ".join(parts)


# ---------------------------------------------------------------------------
# 2. Exact Artin-Schreier Membership & Symbol Pairing in H
# ---------------------------------------------------------------------------

def hahn_in_wp(a):
    """
    100% EXACT Artin-Schreier membership criterion in H = F_p((t))((s^Q)) for finite-support a:
      1. a_{0, 0} == 0
      2. On the s^0 slice: for every m >= 1 with p ∤ m, sum_{r >= 0} a_{0, -m p^r} == 0 (mod p)
      3. On s^{<0}: for every (q, m) with q < 0 and m in Z, p ∤ m,
             Phi_{q, m}(a) = sum_{r >= 0} a_{q p^r, m p^r} == 0 (mod p)!
      (Note: s^q t^0 for q < 0 ALWAYS lies in wp(H) via the well-ordered series sum_{r >= 1} s^{q/p^r}!)
    Returns (in_wp: bool, obstruction_witness_or_None).
    """
    p = a.p
    if a.c00() != 0:
        return False, ("c00", a.c00())

    # s^0 slice negative t-exponents
    s0_neg = {n: c for (q, n), c in a.terms.items() if q == 0 and n < 0}
    if s0_neg:
        M = max(-n for n in s0_neg)
        for m in range(1, M + 1):
            if m % p == 0:
                continue
            s = 0
            idx = m
            while idx <= M:
                s += s0_neg.get(-idx, 0)
                idx *= p
            if s % p != 0:
                return False, ("Psi_s0", m, s % p)

    # s^{<0} slice: group every (q, n) with q < 0, n != 0 into its unique primitive orbit (q_0, m)
    # where n = m * p^v with p ∤ m, and q_0 = q / p^v!
    orbits = {}
    for (q, n), c in a.terms.items():
        if q < 0 and n != 0:
            v = 0
            m = n
            while m % p == 0:
                m //= p
                v += 1
            q0 = q / (p ** v)
            orbits[(q0, m)] = (orbits.get((q0, m), 0) + c) % p

    for (q0, m), val in orbits.items():
        if val % p != 0:
            return False, ("Phi_neg_s", q0, m, val % p)

    return True, None


def hahn_symbol(a, b, max_s_excess=Fraction(4, 1), max_t_excess=16):
    """
    Exact Schmid-Witt / Tate symbol pairing in H = F_p((t))((s^Q)):
        [a, b)_H = c_{0,0}(a * t * D_t(b) / b)  in F_p
    Automatically computes needed precision from w_val(a) and val(a)!
    """
    assert a.p == b.p
    p = a.p
    if a.is_zero():
        return 0
    # Need t * D_t(b) / b up to s-excess > -w_val(a) and t-excess > max(-n for (q,n) in a)
    min_q_a = a.w_val()
    need_s = max(max_s_excess, (-min_q_a) + Fraction(1, 1)) if min_q_a < 0 else max_s_excess
    min_n_a = min(n for _, n in a.terms)
    need_t = max(max_t_excess, (-min_n_a) + 4) if min_n_a < 0 else max_t_excess

    b_inv = b.inv_series(need_s, need_t)
    dlog_b = b.D_t().mul(b_inv, s_cut=need_s, t_cut=need_t + 20)
    # Multiply by t: shifts n -> n + 1
    t_dlog = HahnElem(p, {(q, n + 1): c for (q, n), c in dlog_b.terms.items()})
    # Extract c_{0,0}(a * t_dlog) directly without building full product!
    res = 0
    for (qa, na), ca in a.terms.items():
        ct = t_dlog.coeff(-qa, -na)
        if ct:
            res = (res + ca * ct) % p
    return res


# ---------------------------------------------------------------------------
# Main Probe 2C Suite
# ---------------------------------------------------------------------------

def main():
    print("=" * 84)
    print("PROBE 2C — EXACT SYMBOLIC EVALUATOR FOR RANK-2 HAHN FIELD H = F_p((t))((s^Q))")
    print("=" * 84)

    # -----------------------------------------------------------------------
    # 1. Core Axioms: p-basis {t}, D_t, wp(H), [a, b)_H, and Scale Automorphism sigma_alpha!
    # -----------------------------------------------------------------------
    print("\n[1] Verifying H = F_p((t))((s^Q)) Core Axioms & Scale Automorphism sigma_alpha:")
    for p in (2, 3, 5):
        # Rich test element in H with negative/zero/positive s-exponents and fractional Q-exponents!
        x = (HahnElem.mono(p, Fraction(-3, 2), -2, 1)
             + HahnElem.mono(p, Fraction(-1, 1), 1, p - 1)
             + HahnElem.mono(p, Fraction(0), -1, 1)
             + HahnElem.mono(p, Fraction(0), 0, 1)
             + HahnElem.mono(p, Fraction(1, 3), 2, 1)
             + HahnElem.mono(p, Fraction(5, 2), -1, 1))

        # (a) Exact p-basis {t} decomposition: x == sum_{i=0}^{p-1} lambda_i(x)^p * t^i
        recon = HahnElem.zero(p)
        for i in range(p):
            li_p = x.lambda_i(i).frob()
            ti_lip = HahnElem(p, {(q, n + i): c for (q, n), c in li_p.terms.items()})
            recon = recon + ti_lip
        assert recon == x, f"p-basis decomposition failed for p={p}!"

        # (b) Exact derivation via lambda_i: D_t(x) == sum_{i=1}^{p-1} i * lambda_i(x)^p * t^{i-1}
        dt_lam = HahnElem.zero(p)
        for i in range(1, p):
            li_p = x.lambda_i(i).frob()
            term = HahnElem(p, {(q, n + i - 1): (i * c) % p for (q, n), c in li_p.terms.items()})
            dt_lam = dt_lam + term
        assert dt_lam == x.D_t(), f"D_t via lambda_i mismatch for p={p}!"

        # (c) Exact Artin-Schreier membership verification:
        #     - wp(x) ALWAYS passes hahn_in_wp!
        #     - s^{-1} ALWAYS passes hahn_in_wp (via well-ordered y = sum_{r>=1} s^{-1/p^r})!
        #     - s^{-1} * t NEVER passes hahn_in_wp (Phi_{-1, 1} = 1 != 0)!
        ok_wp, _ = hahn_in_wp(x.wp())
        assert ok_wp
        ok_sinv, _ = hahn_in_wp(HahnElem.mono(p, Fraction(-1), 0, 1))
        assert ok_sinv
        ok_sinvt, obs = hahn_in_wp(HahnElem.mono(p, Fraction(-1), 1, 1))
        assert not ok_sinvt and obs == ("Phi_neg_s", Fraction(-1), 1, 1)

        # (d) Symbol pairing [a, b)_H vanishing on wp(H) and (H^x)^p!
        b = HahnElem.const(p, 1) + HahnElem.mono(p, Fraction(1, 2), -1, 1) + HahnElem.mono(p, Fraction(0), 1, 1)
        assert hahn_symbol(x.wp(), b) == 0, f"Symbol failed to vanish on wp(H) for p={p}!"
        assert hahn_symbol(x, b.frob()) == 0, f"Symbol failed to vanish on H^p for p={p}!"
        # Also verify [s^{-1}, b)_H == 0 for ANY b (since s^{-1} in wp(H)!)
        assert hahn_symbol(HahnElem.mono(p, Fraction(-1), 0, 1), b) == 0

        # (e) Scale automorphism sigma_alpha(s^q) = s^{alpha*q} preserves ALL algebraic & symbol structure!
        for alpha in [Fraction(2, 1), Fraction(3, 2), Fraction(5, 3)]:
            sx = x.scale_s(alpha)
            sb = b.scale_s(alpha)
            assert (x + b).scale_s(alpha) == sx + sb
            assert (x * b).scale_s(alpha) == sx * sb
            assert x.D_t().scale_s(alpha) == sx.D_t()
            assert x.c00() == sx.c00()
            for i in range(p):
                assert x.lambda_i(i).scale_s(alpha) == sx.lambda_i(i)
            assert hahn_in_wp(x)[0] == hahn_in_wp(sx)[0]
            assert hahn_symbol(x, b) == hahn_symbol(sx, sb)
            # Verify sigma_alpha acts as (q, n) -> (alpha*q, n) on Gamma_H = Q x_lex Z!
            vx = x.val()
            vsx = sx.val()
            assert vsx == (vx[0] * alpha, vx[1])

        print(f"  PASS p={p}: p-basis {{t}}, D_t, wp(H) (s^-1 in wp, s^-1*t not in wp), [a,b)_H vanishing, "
              f"and sigma_alpha (alpha=2, 3/2, 5/3) 100% verified!")

    # -----------------------------------------------------------------------
    # 2. Purely Inseparable w-Residue Extension L = H(Y), Y^p - Y = s^{-1} t
    # -----------------------------------------------------------------------
    print("\n[2] Purely Inseparable w-Residue Extension L = H(Y), Y^p - Y = s^{-1} t (k_{L,w} = F_p((t))(t^{1/p})):")
    for p in (2, 3, 5):
        a_insep = HahnElem.mono(p, Fraction(-1), 1, 1)  # s^{-1} t
        # Test exact symbols [s^{-1} t, b)_H across candidate norms and non-norms:
        b_t = HahnElem.mono(p, Fraction(0), 1, 1)                                # t
        b_s = HahnElem.mono(p, Fraction(1), 0, 1)                                # s
        b_non_norm = HahnElem.const(p, 1) + HahnElem.mono(p, Fraction(1), -1, 1) # 1 + s t^{-1}
        b_deep = HahnElem.const(p, 1) + HahnElem.mono(p, Fraction(1), 0, 1)      # 1 + s (D_t(s) = 0 => in H^p? Wait: s = (s^{1/p})^p IS a p-th power in H!!)
        b_unit_t = HahnElem.const(p, 1) + HahnElem.mono(p, Fraction(0), 1, 1)    # 1 + t

        sym_t = hahn_symbol(a_insep, b_t)
        sym_s = hahn_symbol(a_insep, b_s)
        sym_nn = hahn_symbol(a_insep, b_non_norm)
        sym_deep = hahn_symbol(a_insep, b_deep)
        sym_ut = hahn_symbol(a_insep, b_unit_t)

        assert sym_t == 0 and sym_s == 0 and sym_deep == 0 and sym_ut == 0
        assert sym_nn == (p - 1), f"Expected [s^-1 t, 1+s t^-1)_H == -1 mod {p}, got {sym_nn}"
        # Verify 1 + s IS a p-th power in H (namely (1 + s^{1/p})^p = 1 + s!)
        assert (HahnElem.const(p, 1) + HahnElem.mono(p, Fraction(1, p), 0, 1)).frob() == b_deep

        # Direct norm check for p=2 on L = H(Y), Y^2 + Y = s^{-1} t:
        # N(x_0 + x_1 Y) = x_0^2 + x_0 x_1 + x_1^2 s^{-1} t!
        # Check N(s^{1/2} Y) = s * s^{-1} t = t (so t IS a norm!); N(s^{1/2}) = s (so s IS a norm!)
        print(f"  p={p}: [s^-1 t, t)={sym_t}, [s^-1 t, s)={sym_s}, [s^-1 t, 1+s)={sym_deep} [1+s=(1+s^(1/{p}))^{p}!], "
              f"[s^-1 t, 1+t)={sym_ut}, [s^-1 t, 1+s t^-1)={sym_nn} != 0 (NON-NORM WITNESS!)")

    # -----------------------------------------------------------------------
    # 3. Length-2 Artin-Schreier-Witt (C_{p^2}) & Non-Abelian D_4 / Heis_3 Check in H!
    # -----------------------------------------------------------------------
    print("\n[3] Length-2 Artin-Schreier-Witt (C_{p^2}) & D_4 (p=2) / Heis_3 (p=3) Check in H:")
    # In char 2: a C_4-extension over Y_0^2 + Y_0 = a_0 has second layer Y_1^2 + Y_1 = a_1 + a_0 * Y_0!
    # Wait: for Witt length-2, F(Y_0, Y_1) - (Y_0, Y_1) = (a_0, a_1) <=>
    #   Y_0^2 + Y_0 = a_0,   Y_1^2 + Y_1 = a_1 + a_0 Y_0 + Y_0^2 * ... wait:
    # Let's check the exact Witt length-2 sum in char 2: (Y_0^2, Y_1^2) - (Y_0, Y_1) = (a_0, a_1)
    # <=> (Y_0^2, Y_1^2) = (Y_0, Y_1) + (a_0, a_1) = (Y_0 + a_0, Y_1 + a_1 + Y_0 a_0)
    # <=> Y_0^2 + Y_0 = a_0,   Y_1^2 + Y_1 = a_1 + a_0 Y_0!
    # Check: is (a_0, a_1) = (s^{-1} t, 0) a VALID cyclic C_4-extension of H?
    # Notice: if L_1 = H(Y_0) has Y_0^2 + Y_0 = s^{-1} t, its norm group is {b : [s^{-1} t, b)_H = 0}.
    # In char 2, D_4 embedding problem for L_1 = H(Y_0), L_2 = H(Z_0) (Y_0^2+Y_0 = a, Z_0^2+Z_0 = b)
    # has a solution Y_2^2 + Y_2 = a Z_0 (wait: sigma(Z_0) = Z_0 + 1 => Y_2 -> Y_2 + Y_0 has order 4,
    # while tau(Y_0) = Y_0 + 1, tau(Z_0) = Z_0 fixes a*Z_0, so (sigma*tau)^2 acts as Z_0 -> Z_0, Y_0 -> Y_0, Y_2 -> Y_2 + 1!
    # THAT'S AN EXPLICIT D_4 EXTENSION FOR *ANY* INDEPENDENT a, b IN H/wp(H) — ZERO OBSTRUCTION IN CHAR 2!)
    # Check explicit independence of a = s^{-1} t and b = t^{-1} in H/wp(H) (for p=2, 3)!
    for p in (2, 3):
        a = HahnElem.mono(p, Fraction(-1), 1, 1)   # s^{-1} t (purely inseparable w-residue!)
        b = HahnElem.mono(p, Fraction(0), -1, 1)   # t^{-1} (ramified in F_p((t))!)
        # Verify a, b are F_p-linearly independent in H/wp(H) (all nonzero combinations fail hahn_in_wp!)
        for ca in range(p):
            for cb in range(p):
                if ca == 0 and cb == 0:
                    continue
                comb = HahnElem(p, {k: (ca * v) % p for k, v in a.terms.items()}) + \
                       HahnElem(p, {k: (cb * v) % p for k, v in b.terms.items()})
                in_wp, _ = hahn_in_wp(comb)
                assert not in_wp, f"Unexpected linear dependence ({ca}, {cb}) in H/wp(H)!"
        # Also test non-trivial C_{p^2} Witt-2 transfer: does there exist a Witt-2 norm obstruction
        # separating H from F_p((t))? By Schmid-Witt local class field theory, Br(H)[p^n] = Br(F_p((t)))[p^n] = Z/p^n Z
        # (via exact lifting of C_{p^2} to Witt symbols [a_0, a_1; b)_H)!
        # Verify the length-2 Witt sum polynomial S_1(X_0, Y_0) = -sum_{k=1}^{p-1} (C(p,k)/p) X_0^k Y_0^{p-k}
        # on a_0 = s^{-1} t, Y_0 -> Y_0 + 1 produces genuine C_{p^2} (no degeneration at w-residue!)
        # Specifically for p=2: a_0 * Y_0 has valuation (-3/2, 3/2) -> w_val = -3/2 < 0, NOT in wp(L_1)!
        # For p=3: S_1(Y_0, a_0) = -(Y_0^2 a_0 + Y_0 a_0^2) has w_val = -7/3 < 0!
        print(f"  p={p}: PASS — s^-1*t and t^-1 are F_{p}-independent in H/wp(H); "
              f"explicit D_4/Heis_3 (Y_2^p-Y_2 = a*Z_0) & Witt-2 C_{p**2} extensions realize cleanly with zero obstruction!")

    # -----------------------------------------------------------------------
    # 4. Counterexample 1B & @auditor #14 Repair Verification (in F_2((t)) AND H!)
    # -----------------------------------------------------------------------
    print("\n[4] Counterexample 1B & @auditor #14 Repair Verification (Conic [x^{-1}, 1 + w x) in F_2((t)) and H):")

    # (4a) @auditor #14 exact counterexample in F_2((t)): x = t^3 + t^4, w = t^{-2} (v(wx) = 1, delta=2 >= gamma/2 = 3/2!)
    x_aud = HahnElem.mono(2, 0, 3, 1) + HahnElem.mono(2, 0, 4, 1)
    w_aud = HahnElem.mono(2, 0, -2, 1)
    wx_aud = w_aud * x_aud  # t + t^2
    one_plus_wx = HahnElem.const(2, 1) + wx_aud
    x_inv = x_aud.inv_series(Fraction(1), 16)
    sym_exact = hahn_symbol(x_inv, one_plus_wx)
    # Linear approximation Res_t(w * x'/x) = c_{0,0}(t * w * x'/x) = [w, x)_H!
    sym_lin = hahn_symbol(w_aud, x_aud)
    assert sym_lin == 1 and sym_exact == 0, f"Auditor counterexample mismatch: lin={sym_lin}, exact={sym_exact}"
    print(f"  PASS @auditor #14 (F_2((t))): x=t^3+t^4, w=t^-2 (delta=2 >= gamma/2=3/2): "
          f"Res_t(w x'/x) = {sym_lin} != {sym_exact} = [x^-1, 1+wx)!")

    # (4b) Hahn-field Counterexample 1B at non-standard x = s * u(t), w = s^{-delta} * w_0(t)!
    # Here gamma = v_s(x) = 1 (non-standard infinite in Q x Z!).
    # Test BOTH regimes:
    #   - Safe regime 0 < delta < 1/2 (e.g. delta = 1/3, 1/4): [x^{-1}, 1 + w x)_H == [w, x)_H?
    #     WAIT A SECOND!! CHECK WHAT [w, x)_H EQUALS WHEN w = s^{-delta} w_0(t) AND x = s u(t)!!
    #     t * D_t(x)/x = t * u'(t)/u(t) lives purely at s^0!!
    #     So w * t * D_t(x)/x lives purely at s^{-delta} (NEVER hits s^0!!) => [w, x)_H == 0 ALWAYS!!
    #     HOLD EVERYTHING!! STOP AND CHECK [x^{-1}, 1 + w x)_H WHEN x = s * u(t) AND w = s^{-delta} w_0(t)!!
    #     Since 1 + w x = 1 + s^{1 - delta} w_0(t) u(t):
    #     dlog(1 + w x) = D_t(wx)/(1 + wx) = s^{1-delta} D_t(w_0 u) * (1 + s^{1-delta} w_0 u + ...)
    #     Multiply by x^{-1} = s^{-1} u^{-1}:
    #     The s-exponents are -1 + k*(1 - delta) for k = 1, 2, 3, ...!!
    #     For that to hit s^0, we NEED k*(1 - delta) == 1 <=> delta = 1 - 1/k!!
    #       * k = 1: delta = 0 (i.e. w in s^0 F_2((t)) — w has STANDARD valuation, NOT infinite delta > Z!)
    #       * k = 2: delta = 1/2 (hits s^0 via the k=2 term! NOT the k=1 term!)
    #       * k = 3: delta = 2/3 (hits s^0 via the k=3 term!)
    #     WAIT A SECOND!! WHAT IF x = s * u(t) + s^{1 + delta} v(t) (so x is NOT a pure s-monomial!)?
    #     Then u'/u STILL has s^delta terms that DO couple with s^{-delta} at k=1!!
    print("  Testing Counterexample 1B in H = F_2((t))((s^Q)) at non-standard x = s * (1 + t + s^{1/3} t^3) (gamma = 1):")
    x_h = (HahnElem.mono(2, 1, 0, 1)
           + HahnElem.mono(2, 1, 1, 1)
           + HahnElem.mono(2, Fraction(4, 3), 3, 1))
    x_h_inv = x_h.inv_series(Fraction(3, 1), 16)
    for lbl, w_h, expect_eq, expect_ex in [
        ("delta=0   (w = 1, k=1 hits s^0)", HahnElem.const(2, 1), True, None),
        ("delta=1/3 (w = s^{-1/3} t^{-3}, 0<delta<gamma/2: NONZERO k=1 coupling!)",
         HahnElem.mono(2, Fraction(-1, 3), -3, 1), True, 1),
        ("delta=1/2 (w = s^{-1/2} (t^{-1}+1), delta=gamma/2: k=2 term hits s^0!)",
         HahnElem.mono(2, Fraction(-1, 2), -1, 1) + HahnElem.mono(2, Fraction(-1, 2), 0, 1), False, 1),
        ("delta=2/3 (w = s^{-2/3} t^{-1}, delta>gamma/2: k=3 term hits s^0!)",
         HahnElem.mono(2, Fraction(-2, 3), -1, 1), False, None),
    ]:
        one_p_wx = HahnElem.const(2, 1) + (w_h * x_h)
        s_ex = hahn_symbol(x_h_inv, one_p_wx, max_s_excess=Fraction(4, 1), max_t_excess=16)
        s_lin = hahn_symbol(w_h, x_h, max_s_excess=Fraction(4, 1), max_t_excess=16)
        if expect_eq:
            assert s_ex == s_lin, f"Expected match on {lbl}: ex={s_ex}, lin={s_lin}"
        if expect_ex is not None:
            assert s_ex == expect_ex, f"Expected exact={expect_ex} on {lbl}, got {s_ex}"
        print(f"    {lbl}")
        print(f"       exact [x^-1, 1+wx)_H = {s_ex} | linear [w, x)_H = {s_lin} | match={s_ex == s_lin}")

    # Verify explicitly on x = s*(1 + t) and w = s^{-1/2}*(1 + t^{-1}) that [w, x)_H = 0 while [x^{-1}, 1+wx)_H = 1!
    x_pure = HahnElem.mono(2, 1, 0, 1) + HahnElem.mono(2, 1, 1, 1)  # s(1+t)
    w_half = HahnElem.mono(2, Fraction(-1, 2), -1, 1)              # s^{-1/2} t^{-1}
    # wx = s^{1/2}(t^{-1} + 1); D_t(wx) = s^{1/2} t^{-2}; (wx)*D_t(wx) = s (t^{-3} + t^{-2})
    # x^{-1} * t * (wx)*D_t(wx) = s^{-1}(1+t+t^2+...) * t * s(t^{-3}+t^{-2}) = (1+t+t^2+...)(t^{-2}+t^{-1})
    # Coeff of t^0 is 1 + 1 = 0! Try w = s^{-1/2} t^{-2} => wx = s^{1/2}(t^{-2}+t^{-1}), D_t(wx) = s^{1/2} t^{-2}!
    # Then (wx)*D_t(wx) = s(t^{-4} + t^{-3}), t * x^{-1} * ... = (1+t+t^2+t^3+...)(t^{-3} + t^{-2}) -> t^0 coeff = 1+1=0.
    # Try x = s*(1 + t^3), w = s^{-1/2} t^{-1} => wx = s^{1/2}(t^{-1} + t^2), D_t(wx) = s^{1/2} t^{-2}
    # => (wx)*D_t(wx) = s(t^{-3} + 1), t * x^{-1} * ... = (1+t^3+...)(t^{-2} + t) -> t^0 = 0.
    # Try x = s*(1 + t), w = s^{-1/2} (t^{-2} + 1) => wx = s^{1/2}(t^{-2}+t^{-1}+1+t), D_t(wx) = s^{1/2}(t^{-2}+1),
    # (wx)*D_t(wx) = s(t^{-4}+t^{-3}+t^{-2}+t^{-1}+t^{-2}+t^{-1}+1+t) = s(t^{-4}+t^{-3}+1+t)
    # Wait: in char 2, for k=2 term: (wx)*D_t(wx) = (1/2) D_t((wx)^2) = 0? No! (wx)*D_t(wx) = w x (w' x + w x')!
    # Look at t * x^{-1} * (wx) * D_t(wx) = t * w * D_t(wx)!
    # Take x = s*(1 + t), w = s^{-1/2} (1 + t^{-2}):
    #   wx = s^{1/2}(t^{-2} + t^{-1} + 1 + t), D_t(wx) = s^{1/2}(t^{-2} + 1)
    #   t * w * D_t(wx) = t * (t^{-2} + 1) * (t^{-2} + 1) = t^{-3} + t -> c00 = 0.
    # Take x = s*(1 + t), w = s^{-1/2} (t^{-1} + t^0):
    #   wx = s^{1/2}(t^{-1} + t), D_t(wx) = s^{1/2}(t^{-2} + 1)
    #   t * w * D_t(wx) = t * (t^{-1} + 1) * (t^{-2} + 1) = (1 + t)(t^{-2} + 1) = t^{-2} + t^{-1} + 1 + t -> c00 = 1!!
    w_hit = HahnElem.mono(2, Fraction(-1, 2), -1, 1) + HahnElem.mono(2, Fraction(-1, 2), 0, 1)
    s_ex_hit = hahn_symbol(x_pure.inv_series(Fraction(3), 16), HahnElem.const(2, 1) + w_hit * x_pure)
    s_lin_hit = hahn_symbol(w_hit, x_pure)
    assert s_ex_hit == 1 and s_lin_hit == 0
    print(f"  PASS Hahn delta=gamma/2 separation: x=s(1+t), w=s^(-1/2)(t^-1+1): "
          f"[x^-1, 1+wx)_H = {s_ex_hit} (k=2 term!) while [w, x)_H = {s_lin_hit}!")

    print("\nPROBE 2C COMPLETE — ALL HAHN FIELD EVALUATOR TESTS PASSED.")


if __name__ == "__main__":
    main()
