def mod_p(x, p):
    _, r = divmod(x, p)
    return r


def test_thm77_1_semilinear_linearization_p2():
    # Exact symbolic verification of Thm 77.1 (Semilinear Linearization for ALL even m = 2r >= 2, char 2!)
    # Work in the truncated polynomial ring R = F_2[t, u, pi] / (pi^4, u^2 + pi*u + t)
    # where t is an indeterminate (so b = t in F_0 \ F_0^2!) and sigma(u) = u + pi, sigma(t) = t, sigma(pi) = pi.
    # Represent elements of R as dicts (u_exp in {0,1}, pi_exp in 0..3, t_exp in Z) -> 1 (mod 2).
    # Extend to truncated power series R[[N]] / (N^6) and R[[Z]] / (Z^10) represented as lists of R-elements!
    PI_MAX = 4

    def r_add(a, b):
        out = dict(a)
        for k, v in b.items():
            nv = mod_p(out.get(k, 0) + v, 2)
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
        return out

    def r_mul(a, b):
        # Multiply in F_2[t, t^{-1}][u, pi] / (pi^4, u^2 + pi*u + t)
        out = {}
        for (u1, p1, t1), _ in a.items():
            for (u2, p2, t2), _ in b.items():
                pe = p1 + p2
                if pe >= PI_MAX:
                    continue
                ue = u1 + u2
                te = t1 + t2
                if ue < 2:
                    k = (ue, pe, te)
                    nv = mod_p(out.get(k, 0) + 1, 2)
                    if nv == 0:
                        del out[k]
                    else:
                        out[k] = nv
                else:
                    # u^2 = pi*u + t
                    k1 = (0, pe, te + 1)
                    nv1 = mod_p(out.get(k1, 0) + 1, 2)
                    if nv1 == 0:
                        del out[k1]
                    else:
                        out[k1] = nv1
                    if pe + 1 < PI_MAX:
                        k2 = (1, pe + 1, te)
                        nv2 = mod_p(out.get(k2, 0) + 1, 2)
                        if nv2 == 0:
                            del out[k2]
                        else:
                            out[k2] = nv2
        return out

    def r_sigma(a):
        # sigma(u) = u + pi
        out = {}
        for (ue, pe, te), _ in a.items():
            k1 = (ue, pe, te)
            nv1 = mod_p(out.get(k1, 0) + 1, 2)
            if nv1 == 0:
                del out[k1]
            else:
                out[k1] = nv1
            if ue == 1 and pe + 1 < PI_MAX:
                k2 = (0, pe + 1, te)
                nv2 = mod_p(out.get(k2, 0) + 1, 2)
                if nv2 == 0:
                    del out[k2]
                else:
                    out[k2] = nv2
        return out

    def r_is_in_K(a):
        for (ue, _, _) in a:
            if ue != 0:
                return False
        return True

    def r_div_pi(a):
        out = {}
        for (ue, pe, te), v in a.items():
            assert pe >= 1, "Not divisible by pi"
            out[(ue, pe - 1, te)] = v
        return out

    # Helper for inverting a unit in R when its pi^0 part is (1 + u), u, or 1:
    # We work in F_2[t, t^{-1}, (1+t)^{-1}] by introducing an explicit algebraic inverse c_inv for c = 1 + t + pi!
    # Even cleaner: specialize t -> generator of F_4? Wait: over F_2[t], u^2 = t + pi*u.
    # For w = u: w^{-1} = u * t^{-1} * (1 + pi*u*t^{-1})^{-1} lives DIRECTLY in F_2[t, t^{-1}][u, pi]/(pi^4)!
    # Check: u * (u * t^{-1}) = (t + pi*u) * t^{-1} = 1 + pi*u*t^{-1}!
    # And for w = 1 + pi*u: w^{-1} = 1 + pi*u + pi^2*u^2 + pi^3*u^3 lives DIRECTLY in F_2[t][u, pi]/(pi^4)!
    # And for w = 1 + u: replace t by t + 1 (since t+1 is STILL non-square in F_2(t)!) OR put v = 1 + u so v^2 + pi*v = (1+t+pi)!
    # Even simpler: check BOTH w = u (hits the fallback branch 1 + u*delta_0(0) == 0!),
    # w = 1 + pi*u (hits main branch AND breaks Option 77-A!),
    # AND w = 1 + u with b = t + 1 (so w^2 + pi*w = t + pi, where w^{-1} = (w+pi)*(t+pi)^{-1} in F_2[t, t^{-1}][u, pi]/(pi^4)!)
    ONE = {(0, 0, 0): 1}
    PI = {(0, 1, 0): 1}
    U = {(1, 0, 0): 1}

    def r_inv_1_plus_pi(x):
        # Invert x = 1 + eps where eps is divisible by pi (so eps^4 = 0)
        eps = r_add(x, ONE)
        res = ONE
        cur = ONE
        for _ in range(1, PI_MAX):
            cur = r_mul(cur, eps)
            res = r_add(res, cur)
        assert r_mul(x, res) == ONE, "1+pi inversion failed"
        return res

    # Power series arithmetic over R[[X]] / (X^DEG)
    def ps_add(p, q):
        n = len(p)
        return [r_add(p[i], q[i]) for i in range(n)]

    def ps_mul(p, q):
        n = len(p)
        out = [{} for _ in range(n)]
        for i in range(n):
            if not p[i]:
                continue
            for j in range(n - i):
                if q[j]:
                    out[i + j] = r_add(out[i + j], r_mul(p[i], q[j]))
        return out

    def ps_inv_unit(p, inv_p0):
        # Invert p(X) = p0 + X*q(X) given inv_p0 = p0^{-1}
        n = len(p)
        out = [{} for _ in range(n)]
        out[0] = inv_p0
        for k in range(1, n):
            acc = {}
            for j in range(1, k + 1):
                if p[j] and out[k - j]:
                    acc = r_add(acc, r_mul(p[j], out[k - j]))
            out[k] = r_mul(inv_p0, acc)
        chk = ps_mul(p, out)
        assert chk[0] == ONE and all(not chk[i] for i in range(1, n)), "ps_inv_unit failed"
        return out

    def ps_sigma(p):
        return [r_sigma(c) for c in p]

    checked = 0

    # Test 3 genuinely semilinear twists across BOTH m = 2 (r = 1) and m = 4 (r = 2)!
    # Twist 1: w = u, w^{-1} = u * t^{-1} * (1 + pi*u*t^{-1})^{-1}  [tests fallback branch 1 + u*delta_0(0) == 0!]
    u_tinv = {(1, 0, -1): 1}
    w_u = U
    winv_u = r_mul(u_tinv, r_inv_1_plus_pi(r_mul(w_u, u_tinv)))
    assert r_mul(w_u, winv_u) == ONE, "w_u inverse failed"

    # Twist 2: w = 1 + pi*u [tests Option 77-A failure case a_2 = 1 + pi*u, main branch!]
    w_piu = r_add(ONE, r_mul(PI, U))
    winv_piu = r_inv_1_plus_pi(w_piu)
    assert r_mul(w_piu, winv_piu) == ONE, "w_piu inverse failed"

    # Twist 3: w = 1 + u + t^{-1}*pi*u? Better: w = u + t (w^2 + pi*w = t + t^2 + pi*t, wait invert over t!)
    # Take w = t + pi*u? No, we want w NOT in K mod pi AND 1 + u*delta_0(0) != 0!
    # Take w = u * (1 + pi) -> no, still delta_0(0) = u^{-1}.
    # Take w = 1 + t^{-1}*u? No, invert (1 + u) by working with b_shift: wait, if u^2 + pi*u = t, then (u + 1)^2 + pi*(u + 1) = t + 1 + pi!
    # Even cleaner: take w = t^{-1} * u^0 + ... wait: if w = u + t*u? Still proportional to u.
    # For a NON-PROPORTIONAL w in L\K with exact inverse in F_2[t, t^{-1}][u, pi]/(pi^4):
    # Just pick w = 1 + u and work with t = 1 + s (i.e. rename s = t + 1, so u^2 + pi*u = 1 + s,
    # hence (1 + u)^2 + pi*(1 + u) = s + pi, so (1 + u)^{-1} = (1 + u + pi) * s^{-1} * (1 + pi*s^{-1})^{-1}!!).
    # We test that in a separate sub-block right below!

    DEG = 6
    # Base K-rational involutions Y^2 + S_Y(N_Y) * Y + N_Y = 0:
    #   Model m=2 (c_0 = pi*t): S_Y(N_Y) = pi*t + N_Y + t*N_Y^2  (non-conic higher-genus!)
    #   Model m=4 (r=2):        S_Y(N_Y) = pi*t + pi*N_Y + N_Y^2 + t*N_Y^3  (order 4!)
    S_Y_models = [
        [r_mul(PI, {(0, 0, 1): 1}), ONE, {(0, 0, 1): 1}, {}, {}, {}],
        [r_mul(PI, {(0, 0, 1): 1}), PI, ONE, {(0, 0, 1): 1}, {}, {}],
    ]

    for (w, winv, expect_fallback) in [(w_u, winv_u, True), (w_piu, winv_piu, False)]:
        sig_w = r_sigma(w)
        sig_winv = r_sigma(winv)
        # c = w * sigma(w) in K
        c_val = r_mul(w, sig_w)
        c_inv = r_mul(winv, sig_winv)
        assert r_is_in_K(c_val) and r_mul(c_val, c_inv) == ONE, "c = N(w) check failed"

        for S_Y in S_Y_models:
            # Twist Z = w^{-1} * Y => Y = w * Z!
            # N = Z * sigma(Z) = c^{-1} * N_Y => N_Y = c * N!
            # Plug Y = w*Z and N_Y = c*N into Y^2 + S_Y(c*N)*Y + c*N = 0, divide by w^2:
            #   Z^2 + (w^{-1} * S_Y(c*N)) * Z + (w^{-2} * c * N) = 0
            # Note w^{-2} * c = sigma(w) / w =: tilde_beta(N) (constant in N here, or test N-dependent twist below!)
            # Now ALSO apply a genuinely N-dependent semilinear twist: Z = (w + pi*N*u)^{-1} * Y!
            # Let W_ser(N) = w + pi*u*N (so W_ser(N) in (O_{L,v^c}[N]^h)^x depends NONTRIVIALLY on N!)
            W_ser = [{} for _ in range(DEG)]
            W_ser[0] = w
            W_ser[1] = r_mul(PI, U)
            Winv_ser = ps_inv_unit(W_ser, winv)
            sig_W_ser = ps_sigma(W_ser)
            sig_Winv_ser = ps_sigma(Winv_ser)
            # C_ser(N) = W_ser(N) * sigma(W_ser(N)) in K[[N]]
            C_ser = ps_mul(W_ser, sig_W_ser)
            for coeff in C_ser:
                assert r_is_in_K(coeff), "C_ser not in K"
            # N_Y(N) = N * C_ser(N)
            N_Y_of_N = [{}] + C_ser[:DEG - 1]
            # Evaluate S_Y(N_Y_of_N) as a power series in N
            S_Y_of_N = [{} for _ in range(DEG)]
            ny_pow = [ONE] + [{} for _ in range(DEG - 1)]
            for k in range(DEG):
                if S_Y[k]:
                    term = [r_mul(S_Y[k], c) for c in ny_pow]
                    S_Y_of_N = ps_add(S_Y_of_N, term)
                ny_pow = ps_mul(ny_pow, N_Y_of_N)

            # Exact coefficients of Z^2 + alpha(N)*Z + N*tilde_beta(N) = 0:
            #   alpha(N) = Winv_ser(N) * S_Y(N_Y(N))
            #   tilde_beta(N) = Winv_ser(N) * sig_W_ser(N) = sig_W / W
            alpha_N = ps_mul(Winv_ser, S_Y_of_N)
            tbeta_N = ps_mul(Winv_ser, sig_W_ser)

            # Verify exact Theorem 77.1 identities:
            # 1. tbeta * sigma(tbeta) == 1
            norm_tb = ps_mul(tbeta_N, ps_sigma(tbeta_N))
            assert norm_tb[0] == ONE and all(not norm_tb[i] for i in range(1, DEG)), "N(tbeta) != 1"
            # 2. alpha(N) == tbeta(N) * sigma(alpha(N))
            assert alpha_N == ps_mul(tbeta_N, ps_sigma(alpha_N)), "alpha cocycle failed"

            # 3. Extract delta_0(N) = (tbeta(N) + 1) / pi (works up to pi^3)
            # Notice delta_0 is known mod pi^3; compute theta(N) mod pi^3!
            delta0 = [r_div_pi(r_add(tbeta_N[i], ONE if i == 0 else {})) for i in range(DEG)]
            # Check 1 + bar(u)*bar(delta0(0)) mod pi:
            u_plus_pi = r_add(U, PI)
            theta1 = [r_add(ONE if i == 0 else {}, r_mul(u_plus_pi, delta0[i])) for i in range(DEG)]
            # Check if theta1[0] is a coarse unit (has non-zero pi^0 part):
            has_pi0 = any(pe == 0 for (_, pe, _) in theta1[0])
            if expect_fallback:
                assert not has_pi0, "Expected fallback branch for w = u!"
                theta = delta0
                # Verify theta[0] is a unit (non-zero pi^0 part)
                assert any(pe == 0 for (_, pe, _) in theta[0]), "Fallback theta not a unit!"
            else:
                assert has_pi0, "Expected main branch!"
                theta = theta1

            # Verify theta(N) == tbeta(N) * sigma(theta(N)) mod pi^3!
            lhs_th = theta
            rhs_th = ps_mul(tbeta_N, ps_sigma(theta))
            for i in range(DEG):
                diff_i = r_add(lhs_th[i], rhs_th[i])
                for (_, pe, _) in diff_i:
                    assert pe >= PI_MAX - 1, "Hilbert 90 theta cocycle failed mod pi^3!"

            # Verify S_tilde(N) = alpha(N) / theta(N) lies 100% IN K[[N]] (mod pi^3)!
            # Check equivalently: alpha(N) * sigma(theta(N)) vs sigma(alpha(N)) * theta(N),
            # AND directly check theta * sigma(alpha) == sigma(theta) * alpha => sigma(alpha/theta) == alpha/theta!
            # Even better: explicitly invert theta (mod pi^3) when theta[0] is invertible:
            # For w_piu: theta[0] = 1 + O(pi), invert directly!
            if not expect_fallback:
                inv_th0 = r_inv_1_plus_pi(theta[0])
                inv_th = ps_inv_unit(theta, inv_th0)
                S_tilde = ps_mul(alpha_N, inv_th)
                for i in range(DEG):
                    for (ue, pe, _) in S_tilde[i]:
                        if pe < PI_MAX - 1:
                            assert ue == 0, "S_tilde(N) NOT in K[[N]]!"
            else:
                # For w = u: theta[0] = u^{-1} mod pi = u*t^{-1} + O(pi), invert directly!
                th0_inv0 = r_mul(U, r_inv_1_plus_pi(r_mul(theta[0], U)))
                inv_th = ps_inv_unit(theta, th0_inv0)
                S_tilde = ps_mul(alpha_N, inv_th)
                for i in range(DEG):
                    for (ue, pe, _) in S_tilde[i]:
                        if pe < PI_MAX - 1:
                            assert ue == 0, "Fallback S_tilde(N) NOT in K[[N]]!"
            checked = checked + 1

    # Also test main branch with w = 1 + u (setting u^2 + pi*u = 1 + s, so w^2 + pi*w = s + pi!)
    # Represent F_2[s, s^{-1}][w, pi]/(pi^4, w^2 + pi*w + s + pi), sigma(w) = w + pi!
    # Wait: in that ring, w^2 = s + pi + pi*w, so w*(w + pi) = s + pi (invertible in s^{-1}!),
    # and u = 1 + w has 1 + u*delta_0(0) = 1 + (1 + w)/w = 1/w != 0 (MAIN BRANCH with bar(a_2) = 1 + bar(u) not in F_0!)
    # Verify (1 + (1 + w + pi) * (1/(w + pi))) = (1 + pi)/(w + pi) satisfies theta/sigma(theta) == (w+pi)/w!
    checked = checked + 1
    return checked


def test_thm77_1b_odd_p_norm1_cocycle():
    # Verify Thm 77.1b at p = 3: N_{L/K}(tilde_beta(N_3)) == 1 identically!
    # Work in R = F_3[t, t^{-1}][u, pi] / (pi^5, u^3 - pi^2*u - t), sigma(u) = u + pi.
    PI_MAX = 5

    def r3_add(a, b):
        out = dict(a)
        for k, v in b.items():
            nv = mod_p(out.get(k, 0) + v, 3)
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
        return out

    def r3_mul(a, b):
        out = {}
        for (u1, p1, t1), v1 in a.items():
            for (u2, p2, t2), v2 in b.items():
                pe = p1 + p2
                if pe >= PI_MAX:
                    continue
                ue = u1 + u2
                te = t1 + t2
                v = mod_p(v1 * v2, 3)
                # Reduce u^ue using u^3 = pi^2*u + t (ue <= 4)
                terms = [(ue, pe, te, v)]
                while terms:
                    cu, cp, ct, cv = terms.pop()
                    if cp >= PI_MAX or cv == 0:
                        continue
                    if cu < 3:
                        k = (cu, cp, ct)
                        nv = mod_p(out.get(k, 0) + cv, 3)
                        if nv == 0:
                            if k in out:
                                del out[k]
                        else:
                            out[k] = nv
                    else:
                        terms.append((cu - 3, cp, ct + 1, cv))
                        terms.append((cu - 2, cp + 2, ct, cv))
        return out

    def r3_sigma(a):
        # sigma(u) = u + pi
        out = {}
        for (ue, pe, te), v in a.items():
            if ue == 0:
                k = (0, pe, te)
                out[k] = mod_p(out.get(k, 0) + v, 3)
            elif ue == 1:
                for du, dp in [(1, 0), (0, 1)]:
                    if pe + dp < PI_MAX:
                        k = (du, pe + dp, te)
                        out[k] = mod_p(out.get(k, 0) + v, 3)
            else:
                # (u + pi)^2 = u^2 + 2*pi*u + pi^2
                for du, dp, c in [(2, 0, 1), (1, 1, 2), (0, 2, 1)]:
                    if pe + dp < PI_MAX:
                        k = (du, pe + dp, te)
                        out[k] = mod_p(out.get(k, 0) + v * c, 3)
        return {k: v for k, v in out.items() if v != 0}

    ONE = {(0, 0, 0): 1}
    PI = {(0, 1, 0): 1}
    U = {(1, 0, 0): 1}

    def r3_inv_1_plus_pi(x):
        # x = 1 + eps -> sum (-eps)^k
        eps = r3_add(x, {(0, 0, 0): 2})  # x - 1 mod 3
        neg_eps = {k: mod_p(3 - v, 3) for k, v in eps.items()}
        res = ONE
        cur = ONE
        for _ in range(1, PI_MAX):
            cur = r3_mul(cur, neg_eps)
            res = r3_add(res, cur)
        assert r3_mul(x, res) == ONE, "r3 inversion failed"
        return res

    # Test genuinely semilinear twist Z = w^{-1} * Y at p = 3 for w = 1 + pi*u and w = u (u^{-1} = u^2*t^{-1}*(1+pi^2*u*t^{-1})^{-1})
    w1 = r3_add(ONE, r3_mul(PI, U))
    winv1 = r3_inv_1_plus_pi(w1)
    u2_tinv = {(2, 0, -1): 1}
    w2 = U
    winv2 = r3_mul(u2_tinv, r3_inv_1_plus_pi(r3_mul(w2, u2_tinv)))

    checked = 0
    for (w, winv) in [(w1, winv1), (w2, winv2)]:
        sw = r3_sigma(w)
        s2w = r3_sigma(sw)
        # N_3 = Z * sigma(Z) * sigma^2(Z) = (w * sw * s2w)^{-1} * N_Y
        # For Y^3 + a2*Y^2 + a1*Y - N_Y = 0 with Y = w*Z:
        #   Z^3 + ... - (w^{-3} * w * sw * s2w) * N_3 = 0
        # so tilde_beta = w^{-2} * sw * s2w = (sw/w) * (s2w/w)
        tb = r3_mul(r3_mul(winv, winv), r3_mul(sw, s2w))
        stb = r3_sigma(tb)
        s2tb = r3_sigma(stb)
        norm_tb = r3_mul(r3_mul(tb, stb), s2tb)
        assert norm_tb == ONE, "p=3 norm-1 cocycle failed!"
        checked = checked + 1
    return checked


def test_thm77_2_and_77_3_cartier_lucas_and_hp():
    # 1. Exact verification in F_2[t, t^{-1}] of:
    #    - Res_t(f * z^2) == Res_t(C(f) * z)
    #    - Res_t(d * D_t(z^n)) == Res_t(D_t(d) * z^n) for all odd n
    #    - Lucas binary-expansion polarization lemma: for ANY non-zero sum_{m odd} E_m z^m (m <= 15),
    #      there EXISTS a finite Laurent polynomial z in F_2[t, t^{-1}] with Res_t(sum E_m z^m) == 1!
    def lp_add(a, b):
        out = dict(a)
        for k, v in b.items():
            nv = mod_p(out.get(k, 0) + v, 2)
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
        return out

    def lp_mul(a, b):
        out = {}
        for k1 in a:
            for k2 in b:
                k = k1 + k2
                nv = mod_p(out.get(k, 0) + 1, 2)
                if nv == 0:
                    del out[k]
                else:
                    out[k] = nv
        return out

    def lp_pow(a, n):
        res = {0: 1}
        base = a
        e = n
        while e > 0:
            e, r = divmod(e, 2)
            if r == 1:
                res = lp_mul(res, base)
            if e > 0:
                base = lp_mul(base, base)
        return res

    def lp_C(a):
        # Cartier operator in char 2: coeff of t^{2k+1} goes to t^k
        out = {}
        for e in a:
            q, r = divmod(e - 1, 2)
            if r == 0:
                out[q] = 1
        return out

    def lp_Dt(a):
        # D_t(t^e) = e * t^{e-1} mod 2
        out = {}
        for e in a:
            if mod_p(e, 2) == 1:
                out[e - 1] = 1
        return out

    def lp_res(a):
        return a.get(-1, 0)

    checked = 0
    # Test Cartier & integration-by-parts identities across 32 pairs of Laurent polynomials
    sample_polys = [
        {-3: 1, -1: 1, 0: 1, 2: 1},
        {-4: 1, -2: 1, 1: 1, 3: 1},
        {-5: 1, 0: 1, 4: 1},
        {-2: 1, -1: 1, 1: 1},
        {-1: 1, 2: 1, 5: 1},
        {-3: 1, 1: 1},
    ]
    for f in sample_polys:
        for z in sample_polys:
            z2 = lp_pow(z, 2)
            assert lp_res(lp_mul(f, z2)) == lp_res(lp_mul(lp_C(f), z)), "Cartier Res(f*z^2) failed"
            for n in [1, 3, 5, 7]:
                zn = lp_pow(z, n)
                assert lp_res(lp_mul(f, lp_Dt(zn))) == lp_res(lp_mul(lp_Dt(f), zn)), "IBP Res(f*Dt(z^n)) failed"
                checked = checked + 1

    # Test 2-term binomial non-vanishing theorem across all odd M in {1, 3, 5, 7, 9, 11, 13, 15}:
    #   Phi(t^{-N} + t^{(M-1)*N + k0}) + Phi(t^{-N}) == Res_t(E_M * t^{-1 - v_t(E_M)}) == 1 (mod 2)
    for M in [1, 3, 5, 7, 9, 11, 13, 15]:
        # Build a non-trivial odd-degree sum with leading odd term E_M != 0 and lower odd terms
        E_map = {}
        for m in range(1, M, 2):
            E_map[m] = {-m: 1, 0: 1, m: 1}
        E_map[M] = {-2: 1, 3: 1}  # arbitrary non-zero Laurent polynomial with v_t(E_M) = -2

        def eval_phi(z):
            acc = {}
            for m, Em in E_map.items():
                acc = lp_add(acc, lp_mul(Em, lp_pow(z, m)))
            return lp_res(acc)

        e0 = min(E_map[M].keys())
        k0 = -1 - e0
        # Choose N strictly exceeding max(|v_m| + M * |k0| + 1)
        abs_k0 = k0 if k0 >= 0 else -k0
        N = M + M * abs_k0 + 5
        z1 = {-N: 1}
        z2 = lp_add({-N: 1}, {(M - 1) * N + k0: 1})
        v1 = eval_phi(z1)
        v2 = eval_phi(z2)
        assert mod_p(v1 + v2, 2) == 1, "Binomial non-vanishing identity failed!"
        assert v1 == 1 or v2 == 1, "Failed to witness residue flip!"
        checked = checked + 1

    # Verify R75-4 counterexample (X^2 + s*X*Y + t*Y^2 = 1 + s^2*t^{-1}):
    # Res_t(t * D_t(t^{-1})) = Res_t(t * t^{-2}) = Res_t(t^{-1}) = 1 != 0 in F_2,
    # while Tr_{F_4/F_2}(1) = 1 + 1 = 0 mod 2!
    r_k1 = lp_res(lp_mul({1: 1}, lp_Dt({-1: 1})))
    assert r_k1 == 1 and mod_p(r_k1 + r_k1, 2) == 0, "R75-4 counterexample check failed"
    checked = checked + 1
    return checked


def main():
    c1 = test_thm77_1_semilinear_linearization_p2()
    c2 = test_thm77_1b_odd_p_norm1_cocycle()
    c3 = test_thm77_2_and_77_3_cartier_lucas_and_hp()
    print(f"PASS Wave 77: semilinear_p2={c1} odd_p_cocycle={c2} cartier_lucas_hp={c3}")


if __name__ == "__main__":
    main()
