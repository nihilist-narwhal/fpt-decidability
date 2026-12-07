"""Lift a non-monic binary fiber coefficient by coefficient over F2[t]/t^M."""
from random import Random


def product(a, b, precision):
    result = [0] * (len(a) + len(b) - 1)
    mask = (1 << precision) - 1
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            carry = bj
            while carry:
                bit = carry & -carry
                result[i+j] ^= (ai << (bit.bit_length()-1)) & mask
                carry ^= bit
    return result


def lift(f, precision):
    degree = len(f) - 1
    g = [f[0] & 1, f[1] & 1, 1]
    residue = g[0] | (g[1] << 1) | 4
    h = [1] + [0] * (degree - 2)
    for n in range(1, precision):
        gh = product(g, h, n + 1)
        error = sum((((u ^ v) >> n) & 1) << j for j, (u, v) in enumerate(zip(gh, f)))
        # Divide the current error by the monic residue quadratic.
        while error.bit_length() > 2:
            j = error.bit_length() - 3
            h[j] ^= 1 << n
            error ^= residue << j
        for j in range(2):
            g[j] ^= ((error >> j) & 1) << n
    assert product(g, h, precision) == f
    assert g[2] == 1 and [v & 1 for v in h] == [1] + [0] * (degree - 2)


def main():
    rng = Random(7721)
    checks = 0
    for m in (5, 12, 24):
        for degree in range(3, 11):
            for _ in range(8):
                f = [rng.randrange(1 << m) for _ in range(degree + 1)]
                f[2] |= 1
                for i in range(3, degree + 1):
                    f[i] &= ~1
                lift(f, m)
                checks += 1
    print(f"{checks} non-monic factorizations verified coefficientwise.")

    for k in (1, 3, 5, 7):
        precision = 8*k+1
        s = 1 << k
        x = 1 ^ s ^ (1 << (2*k))
        projected = x ^ s
        def mult(a, b):
            return product([a], [b], precision)[0]
        def target(y):
            return mult(y, mult(y, y) ^ 1 ^ (1 << (3*k)))
        def row(y):
            z = 1 ^ y ^ (1 << (3*k))
            return mult(z,z) ^ target(y)
        assert target(x) == mult(mult(s,x), mult(s,x))
        assert row(x) == 0
        value = row(projected)
        assert (value & -value).bit_length()-1 == 3*k
    print("Corrected square-projection witness checked for four odd k.")


if __name__ == "__main__":
    main()
