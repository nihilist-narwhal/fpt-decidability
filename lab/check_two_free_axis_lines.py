"""Exact image comparison for six fixed lines on a binary-norm branch."""

from itertools import product


def multiply(x, y, mask):
    answer = 0
    while y:
        if y & 1:
            answer ^= x
        x = (x << 1) & mask
        y >>= 1
    return answer


def compare(precision):
    size = 1 << precision
    mask = size - 1
    values = range(size)
    mul = [[multiply(x, y, mask) for y in values] for x in values]
    square = [mul[x][x] for x in values]
    fourth = [square[square[x]] for x in values]
    exact_target = (1 << 3) ^ (1 << 4) ^ (1 << 5) ^ (1 << 8) ^ (1 << 13)

    # Direct evaluation after substituting tX,tY,tZ,tW and dividing by t².
    binary_part = {
        (square[x] ^ mul[x][y] ^ square[y] ^ (fourth[x] << 6) ^ (fourth[y] << 3)) & mask
        for x, y in product(values, repeat=2)
    }
    predicted_offsets = {
        value for value in values if not value or ((value & -value).bit_length() - 1) % 2 == 0
    }
    assert binary_part == predicted_offsets
    full, line = set(), set()
    for z, w in product(values, repeat=2):
        mixed = (square[z] ^ mul[z][w] ^ square[w]) << 1
        phi = (mixed ^ (z << 3) ^ (w << 2) ^ (fourth[z] << 4) ^ (fourth[w] << 5)) & mask
        attained = {phi ^ offset for offset in binary_part}
        full.update(attained)
        if z in (0, 1) or w in (0, 1) or z ^ w in (0, 1):
            line.update(attained)
    assert full == set(values)  # second norm scale is t
    assert (exact_target & mask in line) == (precision <= 5)
    expected_misses = {r for r in values if precision >= 6 and (r ^ exact_target) % 64 == 0}
    assert full - line == expected_misses
    return len(full), len(line), sorted(full - line)


if __name__ == "__main__":
    for n in range(3, 9):
        full_count, line_count, misses = compare(n)
        print(f"N={n}  full={full_count}  lines={line_count}  missed={misses}")
