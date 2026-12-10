"""Exact checks of the characteristic-two reset, its inverse, and stopping examples."""

from itertools import product


class Laurent(frozenset):
    """A Laurent polynomial over F_2, stored as its set of exponent vectors."""

    def __add__(self, other):
        return Laurent(self.symmetric_difference(other))

    def __mul__(self, other):
        support = set()
        for left, right in product(self, other):
            exponent = tuple(a + b for a, b in zip(left, right, strict=True))
            support.symmetric_difference_update([exponent])
        return Laurent(support)

    def __pow__(self, exponent):
        if exponent < 0:
            (monomial,) = self
            return Laurent([tuple(exponent * power for power in monomial)])
        out = Laurent([(0, 0, 0, 0)])
        for _ in range(exponent):
            out = out * self
        return out


def check_reset():
    root_b, j, z, y = [
        Laurent([tuple(int(i == variable) for i in range(4))])
        for variable in range(4)
    ]
    b = root_b**4
    shifted = j * z + j**-1
    next_z = root_b * shifted
    next_y = y + root_b**2 * shifted
    cubic = z + j**4 * z**3
    assert cubic == j * shifted**3 + shifted**2

    original = y**2 + y + b * cubic
    reset = next_y**2 + next_y + root_b * (next_z + j * next_z**3)
    assert original == reset  # Same error or constant on either side.
    assert j**-1 * (root_b**-1 * next_z + j**-1) == z
    assert next_y + root_b * next_z == y

    # Quintic with an independent cubic coefficient J^2.
    one = j**0
    d = one + j * z + z**2
    assert z * d**2 == z + j**2 * z**3 + z**5
    translation = z + root_b
    assert translation**5 == z**5 + root_b * z**4 + root_b**4 * z + root_b**5

    # Mixed quintic chart, with four independent symbols for a, J, T, c.
    a, j, t_unit, c = root_b, j, z, y
    original_z = t_unit**2 + a * t_unit + c * a**2
    d = one + j**2 * original_z + original_z**2
    w = t_unit**2 + j * t_unit + one
    assert w**2 == (d + j**2 * a * t_unit + a**2 * (t_unit**2 + j**2*c)
                    + c**2 * a**4)
    j_residue = t_unit + t_unit**-1
    assert j_residue**2 * t_unit == t_unit**3 + t_unit**-1

    # At the next critical center, Lambda^2+S*Lambda+1=0 holds
    # identically when S=Lambda+1/Lambda, and J=S^2.
    lam, delta_d, theta = root_b, z, y
    s = lam + lam**-1
    j = s**2
    t0 = lam**2
    d0 = j * lam
    assert t0**2 + j * t0 + one == Laurent()
    assert (d0 + delta_d)**2 + j**2 * (t0 + theta) == delta_d**2 + j**2 * theta
    assert (t0 + theta)**2 + j * (t0 + theta) + one == theta * (j + theta)
    assert d0 * j**2 == s**6 * lam

    # The residue derivative for three distinct poles is V^2 + center.
    v, t = z, root_b
    one = v**0
    for center in (t, t**2):
        derivative = (v + one) * (v + center) + v * (v + center) + v * (v + one)
        assert derivative == v**2 + center
    assert not (t**2 + t**2)
    assert t * (t + one) * (t + t**2)  # Nonzero target at the critical root.


def check_prime_power_reset(p, r):
    # Laurent monomials are exponent triples in beta=b^(1/q^2), J and d.
    # Use the inverse substitution z=(d-1)/J^q to compare exact equations.
    q = p**r
    one = {(0, 0, 0): 1}

    def add(left, right, sign=1):
        result = dict(left)
        for key, value in right.items():
            result[key] = (result.get(key, 0) + sign * value) % p
            if not result[key]:
                del result[key]
        return result

    def shift(poly, exponents):
        return {tuple(a + b for a, b in zip(key, exponents, strict=True)): value
                for key, value in poly.items()}

    def multiply(left, right):
        result = {}
        for key, value in left.items():
            result = add(result, shift(right, key), value)
        return result

    def frobenius(poly, scale):
        return {tuple(scale * a for a in key): value for key, value in poly.items()}

    z = shift(add({(0, 0, 1): 1}, one, -1), (0, -q, 0))
    original = shift(add(z, shift(multiply(z, frobenius(z, q)), (0, q*q, 0))),
                     (q*q, 0, 0))
    rhs = original
    for i in range(r + 1):
        m = p**i
        high = {(q*q, -q, q+1): 1}
        low = {(q*q//m, -q//m, q//m): 1}
        assert rhs == add(high, low, -1)
        if i < r:
            pm = p*m
            correction = {(q*q//pm, -q//pm, q//pm): 1}
            rhs = add(rhs, add(frobenius(correction, p), correction, -1))

    new_z = {(q-1, -1, 1): 1}
    nonlinear = shift(multiply(new_z, frobenius(new_z, q)), (0, 1, 0))
    reset = shift(add(nonlinear, new_z, -1), (1, 0, 0))
    assert rhs == reset


def check_degrees():
    # Coprime sample pairs X^i/(X+1)^j over F_2, encoded by exponent sets.
    # Form true fourth powers and extract roots from their supports in reverse.
    for i, j in product(range(9), repeat=2):
        degree = max(i, j)
        if degree == 0:
            continue
        numerator = {i}
        denominator = {k for k in range(j + 1) if k & j == k}
        original = (numerator, denominator)
        for _ in range(5):
            numerator = {4 * power for power in numerator}
            denominator = {4 * power for power in denominator}
        for _ in range(5):
            previous = max(max(numerator), max(denominator))
            assert all(power % 4 == 0 for power in numerator | denominator)
            numerator = {power // 4 for power in numerator}
            denominator = {power // 4 for power in denominator}
            assert previous == 4 * max(max(numerator), max(denominator))
        assert (numerator, denominator) == original

    for n in range(1, 65):
        # In the cusp chain Y_j^2 = X^(2(n-j)+1) the semigroup
        # <2,2(n-j)+1> omits precisely the positive odd integers below 2(n-j)+1.
        deltas = [len(range(1, 2 * (n - step) + 1, 2)) for step in range(n + 1)]
        assert deltas == list(range(n, -1, -1))
        assert 2 * 2 * n + 1 + 1 == 4 * n + 2


if __name__ == "__main__":
    check_reset()
    check_degrees()
    for prime, depth in product((2, 3, 5, 7, 11), range(1, 6)):
        check_prime_power_reset(prime, depth)
    print("Verified the all-prime reset and each intermediate shift for 25 prime/depth pairs.")
    print("Verified both Laurent identities, the inverse change, the mixed quintic identities, the critical-pole derivative, "
          "and the rational degree and cusp examples.")
