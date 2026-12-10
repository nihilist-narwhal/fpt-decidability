"""Standard finite tests for the algebra used at arbitrary precision.

Bit i represents the coefficient of t^i over F_2. Determinants are
computed before reduction; the modulus columns must remain nonzero.
"""
from itertools import combinations, product


def multiply(x, y):
    result = 0
    while y:
        if y & 1:
            result ^= x
        y >>= 1
        x <<= 1
    return result


def order(x):
    if not x:
        raise ValueError("zero has no finite order")
    return (x & -x).bit_length() - 1


def least_minor(columns):
    minors = (multiply(x, v) ^ multiply(y, u)
              for (x, y), (u, v) in combinations(columns, 2))
    return min(order(minor) for minor in minors if minor)


def lattice_tests(depth):
    modulus = 1 << depth
    mask = modulus - 1
    pairs = list(product(range(modulus), repeat=2))
    checks = 0
    for c, d in product(pairs, repeat=2):
        columns = (c, d, (modulus, 0), (0, modulus))
        initial = least_minor(columns)
        image = {((multiply(c[0], x) ^ multiply(d[0], y)) & mask,
                  (multiply(c[1], x) ^ multiply(d[1], y)) & mask)
                 for x, y in pairs}
        for target in pairs:
            assert (least_minor((*columns, target)) == initial) == (target in image)
            checks += 1
    return checks


def frobenius_tests(depth):
    mask = (1 << depth) - 1
    target_mask = (1 << (2*depth)) - 1
    pairs = list(product(range(mask+1), repeat=2))

    def expand(pair):
        x, y = pair
        return multiply(x, x) ^ (multiply(y, y) << 1)

    assert {expand(pair) for pair in pairs} == set(range(target_mask+1))
    for (x, y), (z, u) in product(pairs, repeat=2):
        constant = multiply(x, z) ^ (multiply(y, u) << 1)
        linear = multiply(x, u) ^ multiply(y, z)
        lhs = expand((constant & mask, linear & mask))
        rhs = multiply(expand((x, y)), expand((z, u))) & target_mask
        assert lhs == rhs
    return len(pairs)**2


if __name__ == "__main__":
    for depth in (1, 2):
        print(f"depth {depth}: {lattice_tests(depth)} matrix-target pairs")
    for depth in (1, 2, 3, 4):
        print(f"depth {depth}: {frobenius_tests(depth)} Frobenius products")


def check_linearized_box(depth):
    """Check every point of each dyadic box for a three-variable pencil."""
    modulus = 1 << depth
    mask = modulus - 1
    # P=z*x + x*y + t*y. Retain z and center (x,y) at (1,1+t).
    cx, cy = 1, 3
    checks = 0
    for left in range(depth+1):
        right = depth - left
        for z, u, v in product(range(modulus), range(1 << right), range(1 << left)):
            dx, dy = u << left, v << right
            x, y = cx ^ dx, cy ^ dy
            original = multiply(z, x) ^ multiply(x, y) ^ multiply(2, y)
            affine = (multiply(z, cx) ^ multiply(cx, cy) ^ multiply(2, cy)
                      ^ multiply(z ^ cy, dx) ^ multiply(cx ^ 2, dy))
            assert (original & mask) == (affine & mask)
            checks += 1
    return checks


def extract_binary_coordinates(terms, q):
    # Sparse polynomial in t,u,v over F_2, represented by exponent triples.
    result = [set() for _ in range(q)]
    for t_exp, u_exp, v_exp in terms:
        assert u_exp % q == v_exp % q == 0
        j = t_exp % q
        result[j].add((t_exp//q, u_exp//q, v_exp//q))
    return result


if __name__ == "__main__":
    print(f"depth 4: {check_linearized_box(4)} centered pencil evaluations")
    for q in (2, 4, 8):
        encoded = {(j, q*j, q*(q-1-j)) for j in range(q)}
        extracted = extract_binary_coordinates(encoded, q)
        assert extracted == [{(0, j, q-1-j)} for j in range(q)]
    print("Frobenius coordinate reconstruction checked at powers 2, 4 and 8")


def inverse_unit(value, depth):
    root = 1
    for bit in range(1, depth):
        if multiply(value, root) & (1 << bit):
            root ^= 1 << bit
    assert multiply(value, root) % (1 << depth) == 1
    return root


def shear_tests(depth):
    modulus = 1 << depth
    pairs = list(product(range(modulus), repeat=2))
    checks = 0
    for c, d in product(pairs, repeat=2):
        columns = [c, d, (modulus, 0), (0, modulus)]
        s1, row, index = min((order(col[r]), r, j)
                             for j, col in enumerate(columns)
                             for r in range(2) if col[r])
        if row == 1:
            columns = [(y, x) for x, y in columns]
        first, second = columns[index]
        # Enough digits to perform the elimination modulo t^(depth+1);
        # every invariant factor divides t^depth.
        u = multiply(second >> s1, inverse_unit(first >> s1, depth+1))
        sheared = [(x, y ^ multiply(u, x)) for x, y in columns]
        s2 = min(order(y) for _, y in sheared if y)
        assert s1 <= s2 <= depth
        normalized = [(x >> s1, y >> s2) for x, y in sheared]
        assert least_minor(normalized) == 0
        image = {((multiply(c[0], x) ^ multiply(d[0], y)) % modulus,
                  (multiply(c[1], x) ^ multiply(d[1], y)) % modulus)
                 for x, y in pairs}
        for target in pairs:
            x, y = reversed(target) if row == 1 else target
            integral = x % (1 << s1) == 0 and (y ^ multiply(u, x)) % (1 << s2) == 0
            assert integral == (target in image)
            checks += 1
    return checks


if __name__ == "__main__":
    for depth in (1, 2):
        print(f"depth {depth}: {shear_tests(depth)} two-row lattice tests")
