"""Exact finite checks for rational grid reconstruction and the fixed-boundary tower."""

from itertools import product
from math import comb, gcd
from random import Random


def mask(j, i, k):
    return sum((comb(j-1, h) & 1) * (comb(i, h+1) & 1) * (comb(k, j-h) & 1)
               for h in range(j)) % 2


def check_tower(n, q, m):
    # Monomials track both the scale s and the independent unit a. Each
    # exponent is stored in units of 1/Q^m. Coefficients are in F_2.
    lattice = q**m
    s_exp, a_exp = 0, 2*lattice
    board = [[{(0, lattice)} for _ in range(n)] for _ in range(n)]
    last_mask = None
    for j in range(1, m+1):
        s_exp = (lattice+s_exp)//q
        a_exp = (a_exp if j == 1 else lattice+a_exp)//q
        current = [[mask(j, i, k) for k in range(n)] for i in range(n)]
        for i, k in product(range(n), repeat=2):
            I, J = (i+1) % n, (k+1) % n
            rect = current[i][k] ^ current[I][k] ^ current[i][J] ^ current[I][J]
            expected = 1 if last_mask is None else last_mask[I][k] ^ last_mask[i][J]
            assert rect == expected
            if current[i][k]:
                board[i][k].add((s_exp, a_exp))
        last_mask = current
    assert lattice//gcd(lattice, a_exp) == q**m//2
    extension_degree = lattice//2
    stripped_exponent = a_exp//2
    inverse = pow(stripped_exponent, -1, extension_degree)
    corner_power = (1-inverse*stripped_exponent)//extension_degree
    assert inverse*stripped_exponent + corner_power*extension_degree == 1
    assert q*(2*lattice-s_exp) > lattice+s_exp
    assert 3*lattice-s_exp > lattice+s_exp
    cutoff = lattice+s_exp
    reaches_cutoff = False
    for i, k in product(range(n), repeat=2):
        I, J = (i+1) % n, (k+1) % n
        rect = board[i][k] ^ board[I][k] ^ board[i][J] ^ board[I][J]
        report = {(q*d, q*e) for d, e in rect if q*d <= cutoff}
        for d, e in board[I][k]:
            for f, g in board[i][J]:
                if lattice+d+f <= cutoff:
                    report.symmetric_difference_update({(lattice+d+f, e+g)})
        assert all(d == cutoff for d, _ in report)
        reaches_cutoff |= bool(report)
    assert reaches_cutoff
    # Applying the top strip difference recovers the last monomial alone.
    top_strip = list(board[1])
    for _ in range(m):
        top_strip = [x ^ top_strip[(i+1) % n] for i, x in enumerate(top_strip)]
    assert all(x == {(s_exp, a_exp)} for x in top_strip)


def ring_mul(a, b, bits):
    val = 0
    while b:
        if b & 1:
            val ^= a
        a <<= 1
        b >>= 1
    return val & ((1 << bits)-1)


def unit_inverse(a, bits):
    assert a & 1
    b = 1
    for j in range(1, bits):
        b |= ring_mul(a, b, bits) & (1 << j)
    return b


def two_seeds(n, bits=9, kept_bits=5):
    rng = Random(n)
    x = [[rng.randrange(1 << bits) | 1 for _ in range(n)] for _ in range(n)]
    approx = [[None]*n for _ in range(n)]

    def mixed(board, i, j):
        return (board[i][j] ^ board[(i+1) % n][j] ^ board[i][(j+1) % n]
                ^ board[(i+1) % n][(j+1) % n])

    def fill_cycle(d, start, seed):
        approx[start][(d-start) % n] = seed
        for step in range(n-1):
            i = (start+step) % n
            j = (d-i) % n
            I, J = (i+1) % n, (j-1) % n
            approx_product = ring_mul(x[i][j], x[I][J], bits) ^ (rng.randrange(1 << (bits-kept_bits)) << kept_bits)
            approx[I][J] = ring_mul(approx_product, unit_inverse(approx[i][j], bits), bits)

    fill_cycle(0, 0, x[0][0])
    fill_cycle(1, 0, x[0][1])
    for d in range(1, n-1):
        seed = mixed(x, 0, d-1) ^ approx[0][d-1] ^ approx[1][d-1] ^ approx[0][d]
        fill_cycle(d+1, 1, seed)
    for i, j in product(range(n-1), repeat=2):
        approx[i+1][j+1] = mixed(x, i, j) ^ approx[i][j] ^ approx[i+1][j] ^ approx[i][j+1]
    assert approx[0][:2] == x[0][:2]
    for i, j in product(range(n), repeat=2):
        assert (approx[i][j] ^ x[i][j]) % (1 << kept_bits) == 0
        assert mixed(approx, i, j) == mixed(x, i, j)


def check_iteration(n, q, sigma, m):
    # A truncated series model checks the constant Cartier projection and
    # rectangle iteration, including a nonquadratic integral perturbation.
    delta = sum(sigma//q**j for j in range(1, m+1))
    gamma = sigma+delta
    assert sigma % q**m == 0
    modulus = (1 << gamma)-1
    rng = Random(sigma+n+m)
    x = [[rng.getrandbits(gamma) | 1 for _ in range(n)] for _ in range(n)]
    a = [[0]*n for _ in range(n)]
    for i, j in product(range(n), repeat=2):
        if i*j == 0:
            a[i][j] = x[i][j] ^ (rng.getrandbits(gamma-delta) << delta)

    def rect(z, i, j):
        I, J = (i+1) % n, (j+1) % n
        return z[i][j] ^ z[I][j] ^ z[i][J] ^ z[I][J]

    def perturb(z, i, j):
        l, r = z[(i+1) % n][j], z[i][(j+1) % n]
        lr = ring_mul(l, r, gamma)
        return lr ^ ring_mul(l, ring_mul(lr, lr, gamma), gamma)

    def report(z, i, j):
        v = rect(z, i, j)
        power = sum(((v >> k) & 1) << (k*q) for k in range((gamma+q-1)//q))
        return (power ^ (perturb(z, i, j) << sigma)) & modulus

    targets = [[report(x, i, j) for j in range(n)] for i in range(n)]
    for _ in range(m+1):
        d = [[0]*(n-1) for _ in range(n-1)]
        for i, j in product(range(n-1), repeat=2):
            value = (targets[i][j] ^ (perturb(a, i, j) << sigma)) & modulus
            d[i][j] = sum(((value >> k) & 1) << (k//q) for k in range(0, gamma, q))
        for i, j in product(range(n-1), repeat=2):
            a[i+1][j+1] = d[i][j] ^ a[i][j] ^ a[i+1][j] ^ a[i][j+1]
    assert all(report(a, i, j) == targets[i][j] for i, j in product(range(n), repeat=2))


def affine_shift_bound(n):
    # Enumerate all supports independent on each product cycle. The linear
    # shifts are row+column labels equal on each forced-zero bipartite edge.
    cycle_masks = [m for m in range(1 << n)
                   if not m & (((m << 1) & ((1 << n)-1)) | (m >> (n-1)))]
    best = 0
    for support in product(cycle_masks, repeat=n):
        components = list(range(2*n))
        for i, j in product(range(n), repeat=2):
            if not support[(i+j) % n] & (1 << i):
                left, right = components[i], components[n+j]
                components = [left if x == right else x for x in components]
        best = max(best, len(set(components))-1)
    assert best == n//2


if __name__ == "__main__":
    for side in (2, 3, 4):
        affine_shift_bound(side)
    for side in (3, 4, 7, 32):
        two_seeds(side)
    for steps in (1, 2, 3):
        check_iteration(4, 4, 64, steps)
    for args in ((2, 4, 1), (4, 4, 3), (8, 8, 7), (12, 4, 3), (32, 256, 5), (32, 256, 31)):
        check_tower(*args)
    print("Checked affine optima through size 4, two-seed reconstruction through size 32, finite Cartier iteration, and all 31 root layers at Q=256.")
