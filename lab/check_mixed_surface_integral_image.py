"""Compare the integral mixed cubic with its three certificate sets modulo t^7."""
import numpy as np


def check():
    depth = 7
    weights = 3**np.arange(depth)
    digits = (np.arange(3**depth)[:, None] // weights) % 3
    orders = np.where(digits.any(axis=1), (digits != 0).argmax(axis=1), depth)

    def shift(a, places):
        out = np.zeros_like(a)
        out[..., places:] = a[..., :depth-places]
        return out

    def cube(a):
        out = np.zeros_like(a)
        out[..., ::3] = a[..., :out[..., ::3].shape[-1]]
        return out

    def sumset(left, right):
        result = np.zeros(len(digits), dtype=bool)
        for offset in digits[np.unique(right)]:
            result[((digits[left] + offset) % 3) @ weights] = True
        return np.flatnonzero(result)

    squares = np.zeros_like(digits)
    for j in range(depth):
        squares[:, j] = sum(digits[:, i] * digits[:, j-i] for i in range(j+1))
    binary_image = np.zeros(len(digits), dtype=bool)
    # X coefficients of degree >= depth-2 disappear in both terms containing X.
    for x in range(3**(depth-2)):
        mixed = np.zeros_like(digits)
        for j in range(depth-2):
            mixed[:, j+2] = sum(squares[x, i] * digits[:, j-i] for i in range(j+1))
        values = (-shift(cube(digits[x]), 1) - shift(cube(digits), 2) - mixed) % 3
        binary_image[values @ weights] = True

    for s in (0, 1, 2, None):
        as_values = cube(digits)
        if s is not None:
            as_values = (as_values - shift(digits, 2*s)) % 3
        wp = np.unique(as_values @ weights)
        attained = set(sumset(np.flatnonzero(binary_image), wp))
        certificates = []
        if s is not None:
            c0 = sumset(np.flatnonzero(orders == 3*s), wp)
            y = digits[orders == s-1]
            c1 = sumset(c0, ((-shift(cube(y), 2)) % 3) @ weights)
            certificates.extend((set(c0), set(c1)))
        c2 = set()
        for k in range(depth):
            if 3*k+4 >= depth or (s is not None and k > s-2):
                continue
            y3 = cube(digits[orders == k])
            offsets = ((-shift(y3, 2) - shift(y3, 4)) % 3) @ weights
            allowed = sumset(np.flatnonzero(orders > 3*k+4), offsets)
            c2.update(sumset(allowed, wp))
        certificates.append(c2)
        excluded = set.union(*certificates)
        assert sum(map(len, certificates)) == len(excluded)
        assert set(range(3**depth)) - attained == excluded
        name = "0" if s is None else f"t^{s}"
        print(f"S={name}: {len(attained)} attained; certificate counts {list(map(len, certificates))}")


if __name__ == "__main__":
    check()
