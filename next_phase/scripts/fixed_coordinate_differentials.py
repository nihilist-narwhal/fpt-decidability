"""Check the two residue differential calculations used for coordinate selection."""

from itertools import combinations

from sympy import GF, ring


def derivative(value, variable):
    result = value.diff(variable)
    result.strip_zero()  # SymPy ring derivatives may retain zero terms modulo p.
    return result


def check_septic_pairs():
    field, u, v, z, b = ring("u,v,z,b", GF(2))
    f = b * (z + u**16*z**3 + v**16*z**5 + z**7)
    # Differentiating y^2+y=f eliminates dy in favor of the three base columns.
    basis = (u, v, z)
    coords = {"U": u, "V": v, "z": z, "y": f}
    rows = {key: [derivative(value, x) for x in basis] for key, value in coords.items()}
    assert rows["y"] == [field.zero, field.zero, b*(1 + u**8*z + v**8*z**2 + z**3)**2]
    independent_pairs = set()
    for left, right in combinations(coords, 2):
        for i, j in combinations(range(3), 2):
            if rows[left][i]*rows[right][j] != rows[left][j]*rows[right][i]:
                independent_pairs.add((left, right))
                break
    assert independent_pairs == set(combinations(coords, 2)) - {("z", "y")}


def check_affine_presentation(p, d):
    q = p
    while q < d:
        q *= p
    names = ["t", "S"] + [f"X{i}" for i in range(d)]
    field, t, scale, *xs = ring(",".join(names), GF(p))
    packed = sum((t**i * x**q for i, x in enumerate(xs)), field.zero)
    coords = [packed] + [packed + scale*x for x in xs]
    equation = scale**q * coords[0] - sum(t**i*(a-coords[0])**q
                                          for i, a in enumerate(coords[1:]))
    assert not equation
    for i, coord in enumerate(coords[1:]):
        assert (coord-coords[0]).exquo(scale) == xs[i]
        for j, x in enumerate(xs):
            assert not derivative(packed, x)
            assert derivative(coord, x) == (scale if i == j else field.zero)
    # Modulo the scale every raw differential vanishes. The recovered X_i have
    # the identity Jacobian over the residue constants.
    assert all(derivative(x, y) == (field.one if x == y else field.zero)
               for x in xs for y in xs)


if __name__ == "__main__":
    check_septic_pairs()
    for prime, dimension in ((2, 3), (2, 7), (3, 4), (5, 2)):
        check_affine_presentation(prime, dimension)
    print("Verified the five septic pairs and four affine coordinate presentations.")
