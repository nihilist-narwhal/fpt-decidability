"""Verify first-layer ranks and the scaled forest correction on a 32 by 32 grid."""

from fractions import Fraction
from random import Random


def cycle_vertex(n, d, i):
    return n*(i % n) + (d-i) % n


def corners(n, d, i):
    return (cycle_vertex(n, d-1, i), cycle_vertex(n, d, i),
            cycle_vertex(n, d, i+1), cycle_vertex(n, d+1, i+1))


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            lead = row.bit_length() - 1
            if lead not in pivots:
                pivots[lead] = row
                break
            row ^= pivots[lead]
    return len(pivots)


def check_first_layer(n):
    rows = [sum(1 << k for k in corners(n, d, i)) for d in range(n) for i in range(n)]
    assert binary_rank(rows) == (n-1)**2
    if n <= 5:
        # All binary leading displacements with zero rectangle sums.
        smallest = n*n
        for offsets in range(1, 1 << (2*n-1)):
            r = [(offsets >> i) & 1 for i in range(n)]
            c = [0] + [(offsets >> (n+i)) & 1 for i in range(n-1)]
            weight = sum(a ^ b for a in r for b in c)
            smallest = min(smallest, weight)
        assert smallest == n


def check_boundary_replacement(n):
    # Coefficients are polynomials in t over F_2, encoded by their bits.
    rng = Random(n)
    shift = 7
    rows = [rng.getrandbits(6) for _ in range(n)]
    cols = [0] + [rng.getrandbits(6) for _ in range(n-1)]
    z = [[rng.getrandbits(12) for _ in range(n)] for _ in range(n)]
    x = [[1 ^ rows[i] ^ cols[j] ^ (z[i][j] << shift)
          for j in range(n)] for i in range(n)]
    for i in range(1, n):
        for j in range(1, n):
            lower = rng.getrandbits(12)
            changed_z = lower ^ z[i][0] ^ z[0][j] ^ z[0][0]
            changed_x = 1 ^ rows[i] ^ cols[j] ^ (changed_z << shift)
            assert changed_x == x[i][0] ^ x[0][j] ^ x[0][0] ^ (lower << shift)


def ring_product(a, b, mask):
    result = 0
    while b and a:
        if b & 1:
            result ^= a
        a = (a << 1) & mask
        b >>= 1
    return result


def check_forest(n, q, bits):
    # In F_2[t]/(t^bits), choose h=t, s=t^(Q-2) before normalizing.
    # The coefficient of both nonlinear terms in the normalized equation is t.
    assert q >= 4
    assert 1 > Fraction(q-2, q-1)
    mask = (1 << bits)-1
    rng = Random(100*n + q)
    x = [rng.randrange(1 << bits) | 1 for _ in range(n*n)]
    z = [0]*(n*n)
    wanted = [[rng.randrange(1 << bits) for _ in range(n-1)] for _ in range(n)]

    def normalized(d, i):
        a, l, r, b = corners(n, d, i)
        rectangle = z[a] ^ z[l] ^ z[r] ^ z[b]
        frobenius = sum(((rectangle >> k) & 1) << (k*q) for k in range((bits-1)//q+1))
        linear = ring_product(x[l], z[r], mask) ^ ring_product(x[r], z[l], mask)
        return (linear ^ (ring_product(z[l], z[r], mask) << 1) ^ (frobenius << 1)) & mask

    for digit in range(bits):
        step = 1 << digit
        flips = []
        for d in range(n):
            previous = 0
            for i in range(n-1):
                error = ((wanted[d][i] ^ normalized(d, i)) >> digit) & 1
                previous ^= error
                if previous:
                    flips.append(cycle_vertex(n, d, i+1))
        for index in flips:
            z[index] ^= step
    assert any(z)
    assert all(z[cycle_vertex(n, d, 0)] == 0 for d in range(n))
    assert all(normalized(d, i) == wanted[d][i] for d in range(n) for i in range(n-1))


if __name__ == "__main__":
    for size in (2, 3, 4, 5, 8, 32):
        check_first_layer(size)
        check_boundary_replacement(size)
    for n, q, bits in ((3, 4, 9), (6, 8, 12), (32, 256, 10)):
        check_forest(n, q, bits)
    print("Verified rectangle ranks and 992 simultaneous tree corrections through ten normalized digits on the 32-by-32 grid.")
