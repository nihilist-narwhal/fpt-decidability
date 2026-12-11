"""Direct integral images in F_2[t]/(t^5), compared with the review's formulas."""

from itertools import product

PRECISION = 5
SIZE = 1 << PRECISION
VALUES = range(SIZE)


def multiply(x, y):
    result = 0
    while y:
        if y & 1:
            result ^= x
        x = (x << 1) % SIZE
        y >>= 1
    return result


MUL = [[multiply(x, y) for y in VALUES] for x in VALUES]
SQ = [MUL[x][x] for x in VALUES]
FOURTH = [SQ[SQ[x]] for x in VALUES]
EIGHTH = [SQ[FOURTH[x]] for x in VALUES]


def valuation(x):
    return (x & -x).bit_length() - 1


def check_critical_values():
    offsets = [x for x in VALUES if not x or valuation(x) % 2 == 0]
    fiber_count = 0
    for a, b, c in [(2, 4, 8), (6, 10, 28), (0, 2, 2), (4, 16, 8)]:
        for mixed in (0, 2, 4, 12, 16):
            for z in VALUES:
                d = 1 ^ MUL[mixed][z]
                inv = next(value for value in VALUES if MUL[d][value] == 1)
                critical_x = MUL[z][inv]
                phi = (MUL[mixed][MUL[SQ[z]][critical_x]]
                       ^ MUL[a ^ b][FOURTH[critical_x]] ^ MUL[c][FOURTH[z]])
                actual = set()
                for x, y in product(VALUES, repeat=2):
                    actual.add(MUL[a][FOURTH[x]] ^ MUL[b][FOURTH[y]] ^ MUL[c][FOURTH[z]]
                               ^ SQ[x] ^ SQ[y] ^ SQ[z] ^ MUL[x][y] ^ MUL[x ^ y][z]
                               ^ MUL[mixed][MUL[MUL[x][y]][z]])
                assert actual == {phi ^ r for r in offsets}, (a, b, c, mixed, z)
                fiber_count += 1
    return fiber_count


def quartic_image(coefficient_shift):
    axis = [[FOURTH[x] ^ ((EIGHTH[x] << (i + coefficient_shift)) % SIZE)
             for x in VALUES] for i in range(1, 5)]
    image = set()
    for x, y, z in product(VALUES, repeat=3):
        prefix = axis[0][x] ^ axis[1][y] ^ axis[2][z]
        xyz = MUL[MUL[x][y]][z]
        for w in VALUES:
            image.add(prefix ^ axis[3][w] ^ MUL[xyz][w])
    return image


if __name__ == "__main__":
    fibers = check_critical_values()
    assert quartic_image(0) == set(VALUES)
    assert quartic_image(4) == {x for x in VALUES if not x or valuation(x) != 1}
    print(f"{fibers} complete ternary fibers and both four-variable images agree modulo t^5.")
