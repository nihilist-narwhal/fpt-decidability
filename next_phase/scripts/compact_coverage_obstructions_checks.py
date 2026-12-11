#!/usr/bin/env python3
"""
Exact zero-float verification for COMPACT_COVERAGE_SELF_SIMILAR_AND_DEFECT_OBSTRUCTIONS.md:
  1. Verifies the exact algebraic self-similarity identity for every factor r in F_p
     of F_q(a, b; Y) = prod_{r in F_p} (P_q(Y) - (t*a)^{q-1} Y_0 - b + r*(t*a)^q) = 0
     across (p, q) in {(2, 2), (2, 4), (3, 3)}.
  2. Exhaustively verifies 100% surjectivity of F_2 over R_1..R_5 and F_3 over R_1..R_3.
  3. Verifies exact positive fiber-size spectra k_N(a, b) = #{Y in R_N^p : F_p(a, b; Y) = 0},
     confirming the exact split [128, 256] at p = 2, N = 5 matching 2^{N + 2v + 1} (v = 1).
"""

import itertools
import random


def poly_add(a, b, p):
    return tuple((x + y) % p for x, y in zip(a, b))

def poly_sub(a, b, p):
    return tuple((x - y) % p for x, y in zip(a, b))

def poly_mul(a, b, p, N):
    res = [0] * N
    for i, ai in enumerate(a):
        if ai:
            for j in range(N - i):
                bj = b[j]
                if bj:
                    res[i + j] = (res[i + j] + ai * bj) % p
    return tuple(res)

def poly_pow_int(a, e, p, N):
    res = (1,) + (0,) * (N - 1)
    base = a
    while e > 0:
        if e & 1:
            res = poly_mul(res, base, p, N)
        base = poly_mul(base, base, p, N)
        e >>= 1
    return res

def verify_self_similarity_identity():
    rng = random.Random(999)
    for (p, q, N) in [(2, 2, 16), (2, 4, 24), (3, 3, 20)]:
        t_poly = (0, 1) + (0,) * (N - 2)
        t_pows = [poly_pow_int(t_poly, i, p, N) for i in range(q)]
        for _ in range(20):
            A = (0,) + tuple(rng.randrange(p) for _ in range(N - 1))
            B = tuple(rng.randrange(p) for _ in range(N))
            Z = [tuple(rng.randrange(p) for _ in range(N)) for _ in range(q)]
            Aq = poly_pow_int(A, q, p, N)
            Aqm1 = poly_pow_int(A, q - 1, p, N)
            Bq = poly_pow_int(B, q, p, N)
            alpha, b = Aq, Bq
            Y = [poly_add(B, poly_mul(Aqm1, Z[0], p, N), p)] + [poly_mul(Aqm1, Z[i], p, N) for i in range(1, q)]
            A_q_qm1 = poly_pow_int(A, q * (q - 1), p, N)
            alpha_qm1 = poly_pow_int(alpha, q - 1, p, N)
            alpha_q = poly_pow_int(alpha, q, p, N)
            pqY = (0,) * N
            pqZ = (0,) * N
            for i in range(q):
                pqY = poly_add(pqY, poly_mul(t_pows[i], poly_pow_int(Y[i], q, p, N), p, N), p)
                pqZ = poly_add(pqZ, poly_mul(t_pows[i], poly_pow_int(Z[i], q, p, N), p, N), p)
            for r in range(p):
                lhs = poly_add(poly_sub(poly_sub(pqY, poly_mul(alpha_qm1, Y[0], p, N), p), b, p),
                               tuple((r * x) % p for x in alpha_q), p)
                inner = poly_add(poly_sub(poly_sub(pqZ, poly_mul(Aqm1, Z[0], p, N), p), B, p),
                                 tuple((r * x) % p for x in Aq), p)
                rhs = poly_mul(A_q_qm1, inner, p, N)
                assert lhs == rhs
    print("[Suite 1 / Self-Similarity Identity] PASS 100% across (p,q) in {(2,2), (2,4), (3,3)}")

def verify_Fp_surjectivity_and_diversity(p, N):
    elems = list(itertools.product(range(p), repeat=N))
    t_poly = (0, 1) + (0,) * (N - 2) if N >= 2 else (0,)
    pows_p = {e: poly_pow_int(e, p, p, N) for e in elems}
    t_pows = [poly_pow_int(t_poly, i, p, N) for i in range(p)]
    zero = (0,) * N
    fiber_sizes = set()
    for a in elems:
        alpha = poly_mul(t_poly, a, p, N)
        alpha_pm1 = poly_pow_int(alpha, p - 1, p, N)
        alpha_p = poly_pow_int(alpha, p, p, N)
        freq = {}
        for Y in itertools.product(elems, repeat=p):
            acc = zero
            for i in range(p):
                acc = poly_add(acc, poly_mul(t_pows[i], pows_p[Y[i]], p, N), p)
            acc = poly_sub(acc, poly_mul(alpha_pm1, Y[0], p, N), p)
            freq[acc] = freq.get(acc, 0) + 1
        for b in elems:
            cnt = 0
            for v, f_cnt in freq.items():
                base_diff = poly_sub(v, b, p)
                prod = (1,) + (0,) * (N - 1)
                for r in range(p):
                    fac = poly_add(base_diff, tuple((r * x) % p for x in alpha_p), p)
                    prod = poly_mul(prod, fac, p, N)
                    if prod == zero:
                        break
                if prod == zero:
                    cnt += f_cnt
            assert cnt > 0
            fiber_sizes.add(cnt)
    print(f"[Suite 2 / F_{p} over R_{N}] PASS 100% surjective ({len(elems)**2}/{len(elems)**2}); "
          f"distinct positive fiber sizes: {sorted(fiber_sizes)}")
    if p == 2 and N == 5:
        assert sorted(fiber_sizes) == [128, 256]


if __name__ == "__main__":
    verify_self_similarity_identity()
    for N in (1, 2, 3, 4, 5):
        verify_Fp_surjectivity_and_diversity(2, N)
    for N in (1, 2, 3):
        verify_Fp_surjectivity_and_diversity(3, N)
