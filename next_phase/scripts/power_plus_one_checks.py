"""Symbolic checks of the power-plus-one descent over prime fields."""

from sympy import GF
from sympy.polys.rings import ring


def frobenius_shift(root, power, p):
    """Give the change of ordinate removing root**power in favor of root."""
    shift = root.ring.zero
    term = root
    while power > 1:
        assert power % p == 0
        shift += term
        term = term**p
        power //= p
    return shift**p - shift


def check(p, q, n):
    _, s, w, t, j, c = ring("S,W,T,J,C", GF(p))
    if n >= q:
        e = min(q, n // q)
        a = t**e
        eta = j**e
        b = -a * eta**q
        h = s + eta*w**(n // q)
        original = a*h**(q + 1) + b*w**n*h + c*w
        mixed = t*j*w**(n // (q*e))*s**(q // e)
        reduced = a*s**(q + 1) + mixed + c*w
        assert original - reduced == frobenius_shift(mixed, e, p)
        if n < q*q:
            assert reduced.degree(w) == 1
        else:
            assert mixed.degree(w) == n // (q*q) and mixed.degree(s) == 1
    else:
        e = q // n
        theta = j**e
        b = t
        a = -b*theta**n
        original_w = w + theta*s**e
        original = a*s**(q+1) + b*original_w**n*s + c**e*original_w
        linear = c*j*s
        reduced = b*w**n*s + c**e*w + linear
        assert original - reduced == frobenius_shift(linear, e, p)
        assert reduced.degree(s) == 1

    if n == 1:
        return
    common = max(q, n)
    b = t**common
    z = 1 + s
    full = b*(z**(q+1) - z + w**n*z**(p+1))
    roots = [(t**(common//q)*s, q),
             (t**(common//p)*w**(n//p)*s, p),
             (t**(common//n)*w, n)]
    prepared = b*s**(q+1) + b*w**n*(s+s**(p+1)) + sum(r for r, _ in roots)
    assert full - prepared == sum(frobenius_shift(r, e, p) for r, e in roots)
    # With b=t^(-qn), multiply the new linear coefficient by b^(-1).
    assert (w+t**(q-1))**n == w**n+t**(n*(q-1))
    # Dominance at the closed threshold, after multiplication by q(q+p).
    assert q*q <= (q-1)*(q+p)
    for order in (2, q, q+1):
        # Extra coefficients can depend on an untouched parameter.
        tail_coefficient = 1 + j
        g = c**n + s + s**order*tail_coefficient
        full = b*(z**(q+1)-z+w**n*g)
        pure_roots = [(t**(common//q)*s, q), (t**(common//n)*c*w, n)]
        core = b*(s**(q+1)+w**n*s) + sum(root for root, _ in pure_roots)
        assert full - core - b*w**n*s**order*tail_coefficient == sum(
            frobenius_shift(root, e, p) for root, e in pure_roots)
        assert q*q <= (q-1)*(q+order)


if __name__ == "__main__":
    cases = [(2, 8, 6), (3, 9, 4), (5, 5, 3)]
    count = 0
    for p, largest_q, largest_m in cases:
        q = p
        while q <= largest_q:
            for m in range(largest_m + 1):
                check(p, q, p**m)
                count += 1
            q *= p
    print(f"Verified descent and terminal identities in {count} cases, "
          "and the positive-parameter translation for each N > 1.")
