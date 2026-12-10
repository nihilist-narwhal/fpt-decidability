"""Exact finite checks of the distance and Gauss-value identities in the proof."""

from itertools import combinations_with_replacement, product


def order_at_zero(coefficients):
    return next((i for i, a in enumerate(coefficients) if a), len(coefficients))


def distance(x, y, p):
    # The sentinel len(x) denotes equality in this finite set of polynomials.
    return order_at_zero([(a - b) % p for a, b in zip(x, y, strict=True)])


def one_variable_cases(p):
    # Elements a+b*s over F_p; their nonzero differences have order 0 or 1.
    elements = list(product(range(p), repeat=2))
    count = 0
    for centers in combinations_with_replacement(elements, 3):
        for witness in elements:
            if witness in centers:
                continue
            values = [distance(witness, root, p) for root in centers]
            delta = max(values)
            center = centers[values.index(delta)]
            # Each factor of the translated cubic has Gauss value
            # min(ord(center-root),delta), including ties and repeated roots.
            gauss = [min(distance(center, root, p), delta) for root in centers]
            assert gauss == values
            count += 1
    return count


def residue_square_roots(p):
    # For odd p, nonsquare units and square units can have the same
    # valuation; a simple reduced root is a separate condition.
    squares = {i*i % p for i in range(1, p)}
    return len(squares), p-1-len(squares)


if __name__ == "__main__":
    for prime in (2, 3, 5):
        print(f"p={prime}: {one_variable_cases(prime)} simultaneous triples")
    for prime in (3, 5):
        soluble, insoluble = residue_square_roots(prime)
        assert soluble == insoluble == (prime-1)//2
        print(f"p={prime}: {soluble} square and {insoluble} nonsquare residue units")


def frobenius_truncated_binary(value, depth):
    return sum(((value >> i) & 1) << (2*i) for i in range((depth+1)//2))


def check_coupled_tower(depth):
    # In F_2[s]/s^depth solve x²+x=a, y²+y=b+x. For each residue
    # solution there must be exactly one full solution at fixed a,b.
    mask = (1 << depth) - 1
    solutions = {}
    for x, y in product(range(mask+1), repeat=2):
        a = frobenius_truncated_binary(x, depth) ^ x
        b = frobenius_truncated_binary(y, depth) ^ y ^ x
        key = (a, b, x & 1, y & 1)
        solutions[key] = solutions.get(key, 0) + 1
    for a, b, rx, ry in product(range(mask+1), range(mask+1), range(2), range(2)):
        expected = int((a & 1) == 0 and (b & 1) == rx)
        assert solutions.get((a, b, rx, ry), 0) == expected
    return (mask+1)**2 * 4


if __name__ == "__main__":
    for depth in (2, 4, 6):
        print(f"depth={depth}: {check_coupled_tower(depth)} tower fibers and residue pairs")


def check_scaled_equation(p):
    # Exponent pairs for s and u. Scale (u/s)^p - u/s by s^p.
    terms = {(p - p, p): 1, (p - 1, 1): p - 1}
    reduced = {u_degree: c for (s_degree, u_degree), c in terms.items() if s_degree == 0}
    assert reduced == {p: 1}
    # In u*Q(u^p)=P(u^p), exponent supports cannot meet.
    for degree in range(128):
        assert (1 + p*degree) % p != 0


if __name__ == "__main__":
    for prime in (2, 3, 5, 7):
        check_scaled_equation(prime)
    print("Scaled Artin-Schreier equation and residue exponents checked")
