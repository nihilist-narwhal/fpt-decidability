"""Compare actual Gram images against the odd-prime lattice criterion and depth count."""

from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product

from check_binary_form_projection import ring_tables


def anisotropic_dimension(p, dimension, disc):
    if dimension == 0 or dimension % 2:
        return dimension % 2
    minus_nonsquare = int(p % 4 == 3)
    return 2 * (disc ^ ((dimension // 2 % 2) * minus_nonsquare))


def allowed(p, m, source_disc, even_rank, even_disc, odd_rank, odd_disc):
    negative_even_disc = even_disc ^ ((even_rank % 2) * int(p % 4 == 3))
    defect = anisotropic_dimension(p, m + even_rank, source_disc ^ negative_even_disc)
    defect += anisotropic_dimension(p, odd_rank, odd_disc)
    return even_rank + odd_rank + defect <= m


@lru_cache(None)
def residue_classes(p, size):
    pairs = list(combinations_with_replacement(range(size), 2))
    classes = Counter()
    squares = {i*i % p for i in range(1, p)}
    for values in product(range(p), repeat=len(pairs)):
        a = [[0]*size for _ in range(size)]
        for (i,j), value in zip(pairs, values):
            a[i][j] = a[j][i] = value
        rank = disc = 0
        while a:
            pivot = next((i for i in range(len(a)) if a[i][i]), None)
            if pivot is None:
                off = next(((i,j) for i,j in combinations_with_replacement(range(len(a)),2)
                            if a[i][j]), None)
                if off is None:
                    break
                pivot,j = off
                for k in range(len(a)):
                    a[pivot][k] = (a[pivot][k] + a[j][k]) % p
                for k in range(len(a)):
                    a[k][pivot] = (a[k][pivot] + a[k][j]) % p
            d = a[pivot][pivot]
            keep = [i for i in range(len(a)) if i != pivot]
            a = [[(a[i][j]-a[i][pivot]*a[pivot][j]*pow(d,-1,p)) % p for j in keep] for i in keep]
            rank += 1
            disc ^= int(d not in squares)
        classes[rank,disc] += 1
    return classes


def depth_count(p, n, m, r, source_disc):
    @lru_cache(None)
    def count(s, length, e, de, o, do):
        if length == 0:
            return int(allowed(p,m,source_disc,e,de,o,do))
        result = 0
        for (j, unit_disc), multiplicity in residue_classes(p,s).items():
            lift_bits = (length-1)*(j*(j+1)//2+j*(s-j))
            if (n-length) % 2:
                child = count(s-j,length-1,e,de,o+j,do ^ unit_disc)
            else:
                child = count(s-j,length-1,e+j,de ^ unit_disc,o,do)
            result += multiplicity*p**lift_bits*child
        return result
    return count(r,n,0,0,0,0)


def check(p,n,m,r):
    elements, index, add, mul = ring_tables(p,n)
    squares = {i*i % p for i in range(1,p)}
    ns = next(i for i in range(1,p) if i not in squares)
    pairs = list(combinations_with_replacement(range(r),2))
    rows = {tuple(mul[v[i]][v[j]] for i,j in pairs)
            for v in product(range(len(elements)), repeat=r)}
    # A sum of m independent row Grams enumerates every possible witness matrix.
    base = {(0,)*len(pairs)}
    for _ in range(m-1):
        base = {tuple(add[x][y] for x,y in zip(a,b)) for a in base for b in rows}
    for source_disc, last in enumerate([1,ns]):
        scale = index[(last,) + (0,)*(n-1)]
        scaled = {tuple(mul[scale][y] for y in row) for row in rows}
        image = {tuple(add[x][y] for x,y in zip(a,b)) for a in base for b in scaled}
        predicted = depth_count(p,n,m,r,source_disc)
        assert predicted == len(image), (p,n,m,r,source_disc,predicted,len(image))
        # Compare membership too, including square classes, mixed parities and zero blocks.
        types = [None] + list(product(range(n), [0,1]))
        for diag in combinations_with_replacement(types,r):
            rank,disc = [0,0],[0,0]
            target = []
            for i,j in pairs:
                entry = 0
                if i == j and diag[i] is not None:
                    exponent,bit = diag[i]
                    rank[exponent%2] += 1
                    disc[exponent%2] ^= bit
                    entry = index[tuple((ns if bit else 1) if k==exponent else 0 for k in range(n))]
                target.append(entry)
            assert (tuple(target) in image) == allowed(p,m,source_disc,rank[0],disc[0],rank[1],disc[1])
        print(f"p={p} N={n} source={m} target={r} nonsquare_det={source_disc}: {predicted}")


if __name__ == "__main__":
    for args in [(3,1,3,4),(3,1,4,3),(3,2,3,2),(3,2,4,2),(3,3,2,2),
                 (3,4,3,1),(5,1,3,3),(5,2,3,1),(7,2,4,1)]:
        check(*args)
