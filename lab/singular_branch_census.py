"""Exact census for Z^p+t^a Z=tG(X)+t^2 H(X) over F_p[[t]]."""
from itertools import product

import numpy as np


def digits(p, precision):
    indices = np.arange(p**precision, dtype=np.int64)
    return np.stack([(indices // p**j) % p for j in range(precision)], axis=1)


def multiply(left, right, p):
    result = np.zeros_like(left)
    for j in range(left.shape[1]):
        for i in range(j + 1):
            result[:, j] += left[:, i] * right[:, j - i]
    return result % p


def obstruction_map(p, a, precision):
    """Rows giving linear tests that vanish exactly on the additive image."""
    mat = np.zeros((precision, precision), dtype=np.int64)
    for j in range(precision):
        if p * j < precision:
            mat[p * j, j] += 1
        if a + j < precision:
            mat[a + j, j] += 1
    work = np.concatenate((mat % p, np.eye(precision, dtype=np.int64)), axis=1)
    rank = 0
    for col in range(precision):
        indices = np.flatnonzero(work[rank:, col])
        if not indices.size:
            continue
        pivot = rank + indices[0]
        work[[rank, pivot]] = work[[pivot, rank]]
        work[rank] = (work[rank] * pow(int(work[rank, col]), -1, p)) % p
        for j in range(precision):
            if j != rank:
                work[j] = (work[j] - work[j, col] * work[rank]) % p
        rank += 1
    projection = work[rank:, precision:]
    # Independent image check: enumerate Z directly, compare as sets of residues.
    all_digits = digits(p, precision)
    frobenius = np.zeros_like(all_digits)
    frobenius[:, ::p] = all_digits[:, :frobenius[:, ::p].shape[1]]
    if a < precision:
        frobenius[:, a:] += all_digits[:, :precision - a]
    image = np.unique((frobenius % p) @ (p ** np.arange(precision)))
    expected = np.flatnonzero(np.all((all_digits @ projection.T) % p == 0, axis=1))
    assert np.array_equal(image, expected)
    return projection


def conductor(p, a):
    d, remainder = divmod(a, p - 1)
    return a + d + int(remainder != 0 or p == 2)


def polynomial_values(p, precision, degree):
    x = digits(p, precision)
    one = np.zeros_like(x)
    one[:, 0] = 1
    powers = [one]
    for _ in range(degree):
        powers.append(multiply(powers[-1], x, p))
    coeffs = np.array(list(product(range(p), repeat=degree + 1)), dtype=np.int64)
    values = (coeffs @ np.stack(powers).reshape(degree + 1, -1)) % p
    return coeffs, values.reshape(len(coeffs), len(x), precision)


def signature(values, shift, projection, p):
    precision = values.shape[2]
    if shift >= precision:
        return np.zeros(values.shape[:2], dtype=np.int64)
    projected = values[:, :, :precision-shift] @ projection[:, shift:].T
    return (projected % p) @ (p ** np.arange(len(projection)))


def stage(p, a, precision, degree, save_masks=False):
    coeffs, values = polynomial_values(p, precision, degree)
    projection = obstruction_map(p, a, precision)
    left = signature(values, 1, projection, p)
    right = signature(-values, 2, projection, p)
    counts = []
    masks = []
    for row in left:
        ok = right == row
        counts.append(ok.reshape(len(coeffs), -1, p).sum(axis=1))
        if save_masks:
            packed = np.packbits(ok, axis=1, bitorder='little')
            masks.extend(int.from_bytes(b.tobytes(), 'little') for b in packed)
    return coeffs, np.concatenate(counts), masks


def compare(counts, exact):
    soluble = exact.any(axis=1)
    top = counts == counts.max(axis=1, keepdims=True)
    strict_miss = soluble & ~(top & exact).any(axis=1)
    split_tie = soluble & (top & exact).any(axis=1) & (top & ~exact).any(axis=1)
    false_survivors = int(((counts > 0) & ~exact).sum())
    return int(strict_miss.sum()), int(split_tie.sum()), false_survivors


def odd_prediction(p, a, coeffs):
    out = []
    for g in coeffs:
        for h in coeffs:
            branch = []
            for r in range(p):
                gv = sum(int(c) * r**j for j, c in enumerate(g)) % p
                gd = sum(j * int(c) * r**(j-1) for j, c in enumerate(g) if j) % p
                hv = sum(int(c) * r**j for j, c in enumerate(h)) % p
                branch.append(gv == 0 and (a == 1 or gd != 0 or hv == 0))
            out.append(branch)
    return np.array(out)


def coupled(p, a, degree):
    precision = conductor(p, a)
    coeffs, exact, masks = stage(p, a, precision, degree, True)
    residue = [sum(1 << int(i) for i in np.flatnonzero(row)) for row in exact]
    total = overlap = incompatible = 0
    example = None
    for i, left in enumerate(masks):
        for j in range(i):
            total += 1
            if residue[i] & residue[j]:
                overlap += 1
                if not (left & masks[j]):
                    incompatible += 1
                    if example is None:
                        example = (divmod(i,len(coeffs)), divmod(j,len(coeffs)))
    print('paired', p, a, degree, total, overlap, incompatible, 'first rows', example)


def binary_product(x, y, size):
    result = 0
    while y:
        if y & 1:
            result ^= x
        x <<= 1
        y >>= 1
    return result % size


def binary_power(x, degree, size):
    result = 1
    while degree:
        if degree & 1:
            result = binary_product(result, x, size)
        x = binary_product(x, x, size)
        degree //= 2
    return result


def direct_dyadic_check(a, precision, sharp_pair=False):
    """Count directly in the truncated polynomial ring, grouping Z by image."""
    size = 2**precision
    image_counts = [0] * size
    for z in range(size):
        image_counts[(binary_product(z, z, size) ^ (z << a)) % size] += 1

    counts = [0, 0]
    perturbed = [0, 0]
    for x in range(size):
        u = x ^ 1
        h = binary_product(u, u, size)
        power = binary_power(x, a if sharp_pair else 4, size)
        g = binary_product(power, u, size)
        if sharp_pair:
            g ^= binary_product(binary_power(x, 4*a, size), h, size)
        rhs = ((g << 1) ^ (h << 2)) % size
        counts[x % 2] += image_counts[rhs]
        if sharp_pair:
            delta = binary_power(binary_product(x, u, size), 2*a - 1, size)
            rhs_delta = (delta << 1) % size
            if precision <= 2*a:
                assert rhs_delta == 0
            perturbed[x % 2] += image_counts[rhs ^ rhs_delta]
    return (counts, perturbed) if sharp_pair else counts


def predicted_dyadic(a, n):
    assert a % 4 == 2 and a >= 6 and n >= 2
    if n >= a + 2:
        return [0, 2**n]
    min_x = (n + 2) // 4
    min_d = (n + 1) // 2
    return [2**(2*n - min_x - min_d), 2**n]


def check_common_digit(p, degree):
    """Compare the common first-digit rule to full X-prefix masks at a=2."""
    coeffs, _, masks = stage(p, 2, 3, degree, True)
    prefix_mask = (1 << (p**2)) - 1
    for index, full_mask in enumerate(masks):
        gi, hi = divmod(index, len(coeffs))
        g, h = coeffs[gi], coeffs[hi]
        allowed = 0
        for r in range(p):
            if sum(c * r**j for j, c in enumerate(g)) % p:
                continue
            deriv = sum(j * c * r**(j-1) for j, c in enumerate(g) if j)
            value = sum(c * r**j for j, c in enumerate(h))
            for digit in range(p):
                if (deriv * digit + value) % p == 0:
                    allowed |= 1 << (p * digit + r)
        for high_digit in range(p):
            assert ((full_mask >> (high_digit * p**2)) & prefix_mask) == allowed
    print('common-digit masks verified', p, degree, len(masks))


if __name__ == '__main__':
    for p, a in product((2, 3), (2, 3, 4)):
        degree = 3
        n = conductor(p, a)
        coeffs, counts, _ = stage(p, a, n, degree)
        exact = counts > 0
        if p == 3:
            assert np.array_equal(exact, odd_prediction(p, a, coeffs))
        print('census', p, a, 'cutoff', n, 'polynomials', len(exact),
              'soluble', exact.any(axis=1).sum(), 'live branches', exact.sum())
        for k in range(2, n):
            _, early, _ = stage(p, a, k, degree)
            print('  depth', k, 'strict miss / mixed top tie / false branches',
                  *compare(early, exact))
    coupled(2, 3, 3)
    coupled(3, 3, 2)
    check_common_digit(3, 3)
    check_common_digit(5, 1)
    for a in (6, 10, 14):
        for n in range(2, a + 3):
            actual = direct_dyadic_check(a, n)
            assert actual == predicted_dyadic(a, n), (a, n, actual)
            print('adversary', a, n, *actual)
    for a in (4, 8, 12):
        for n in range(2, a + 2):
            assert direct_dyadic_check(a, n) == direct_dyadic_check(a + 2, n)
        assert direct_dyadic_check(a, a + 4)[0] > 0
        print('matched drifts verified', a, a + 2)

    for a in (4, 8):
        for n in (2*a, 2*a + 1):
            good, bad = direct_dyadic_check(a, n, sharp_pair=True)
            assert good[1] == bad[1] == 2**n
            if n == 2*a:
                assert good[0] == bad[0] == 2**(3*a - 2)
            else:
                assert good[0] > 0 and bad[0] == 0
            print('same drift', a, n, good, bad)
