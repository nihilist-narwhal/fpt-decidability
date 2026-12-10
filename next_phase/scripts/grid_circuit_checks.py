"""Exact checks of unit-wire arithmetic and both periodic edges in characteristic two."""

from itertools import product


def multiply(left, right):
    """Multiply polynomials over F_2 represented by bit coefficients."""
    result = 0
    while right:
        if right & 1:
            result ^= left
        left <<= 1
        right >>= 1
    return result


def frobenius(poly, q):
    return sum(1 << (q * i) for i in range(poly.bit_length()) if poly >> i & 1)


def divisible(poly, order):
    return poly & ((1 << order) - 1) == 0


def unit(value):
    return 1 ^ (value << 1)


def affine_product_check(ux, uy, uz, aux):
    return divisible(aux ^ ux ^ uy ^ 1 ^ ((uz ^ 1) << 1), 5)


def check_gates():
    # Source modulus t^3, encoded sum modulus t^4, product modulus t^5.
    for x, y, z in product(range(8), repeat=3):
        ux, uy, uz = map(unit, (x, y, z))
        assert divisible(ux ^ uy ^ uz ^ 1, 4) == (x ^ y == z)
        for aux in range(1, 32, 2):
            gate = divisible(aux ^ multiply(ux, uy), 5)
            accepted = gate and affine_product_check(ux, uy, uz, aux)
            assert accepted == (gate and divisible(multiply(x, y) ^ z, 3))


def check_odd_characteristic_gates():
    # In F_p[t]/(t^3) encode a source over F_p = R/tR.
    for p in (3, 5):
        for x, y, z, linear_error, quadratic_error in product(range(p), repeat=5):
            ux, uy = (1, x, 0), (1, y, 0)
            aux = (1, (x + y + linear_error) % p, (x * y + quadratic_error) % p)
            actual_product = tuple(
                sum(ux[i] * uy[n - i] for i in range(n + 1)) % p for n in range(3)
            )
            # The affine guard is aux - ux - uy + (1 - t*(uz-1)).
            terms = [aux, tuple(-c for c in ux), tuple(-c for c in uy), (1, 0, -z)]
            affine = tuple(sum(column) % p for column in zip(*terms))
            accepted = aux == actual_product and affine == (0, 0, 0)
            assert accepted == (linear_error == quadratic_error == 0 and x * y % p == z)
            # The prefix starts at one and accumulates terms shifted by t.
            prefix = [1, 0, 0, 0]
            for term in terms:
                for i, coefficient in enumerate(term, start=1):
                    prefix[i] = (prefix[i] + coefficient) % p
            assert (prefix == [1, 0, 0, 0]) == (affine == (0, 0, 0))


def check_board(q, corrupt_aux=False):
    x, y = 3, 6
    z = multiply(x, y) & 7
    ux, uy, uz = map(unit, (x, y, z))
    aux = multiply(ux, uy) ^ (2 if corrupt_aux else 0)
    # Calibrate x, y, z, auxiliary, then read x*y on the last pair.
    labels = [1, ux, 1, uy, 1, uz, 1, aux, ux, uy] * 2
    n = len(labels)
    h_order = 5 * q
    s_order = h_order * q
    baseline = [frobenius(label, q) for label in labels]
    strip = [0]
    for i in range(n):
        strip.append(strip[-1] ^ multiply(labels[i], labels[(i + 1) % n]))
    assert strip.pop() == 0
    columns = [(base, base ^ (offset << h_order)) for base, offset in zip(baseline, strip)]
    read = []
    for i in range(n):
        row, below = columns[i], columns[(i + 1) % n]
        for j in range(2):  # all square columns alternate, including the seam
            k = 1 - j
            assert row[j] & 1
            rectangle = row[j] ^ row[k] ^ below[j] ^ below[k]
            edge = multiply(below[j], row[k])
            raw_report = frobenius(rectangle, q) ^ (edge << s_order)
            assert divisible(raw_report, s_order + h_order)
            if j == 0:
                assert divisible(rectangle, h_order)
                read.append(rectangle >> h_order)
    decoded = read[0:8:2]
    assert decoded == [ux, uy, uz, aux]
    assert all(divisible(baseline[i] ^ 1, h_order) for i in range(0, 8, 2))
    assert divisible(baseline[8] ^ baseline[1], h_order)
    assert divisible(baseline[9] ^ baseline[3], h_order)
    assert divisible(read[8] ^ decoded[3], 5) == (not corrupt_aux)
    assert affine_product_check(*decoded) == (not corrupt_aux)
    # One-cell perturbation by h leaves the baseline-copy test intact but
    # changes the normalized power term by 1 on the adjacent square.
    bad_rectangle = (read[0] ^ 1) << h_order
    bad_edge = multiply(columns[1][0], columns[0][1] ^ (1 << h_order))
    assert not divisible(frobenius(bad_rectangle, q) ^ (bad_edge << s_order), s_order + h_order)


if __name__ == "__main__":
    check_gates()
    check_odd_characteristic_gates()
    for exponent in (2, 4, 256):
        for bad_aux in (False, True):
            check_board(exponent, bad_aux)
    print("Passed 8192 source/auxiliary assignments, odd-prime sign and prefix checks, and six full periodic grid cases (Q=2,4,256).")
