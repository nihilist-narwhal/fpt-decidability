"""Check distinct represented forms over truncated polynomial rings by enumeration."""

from collections import Counter
from itertools import product
from math import comb


def support_prediction(p, n, r, split):
    d = r - 1
    lines = (p**r - 1) // (p - 1)
    quadratic_lines = (p**(2*r) - 1) // (p*p - 1)
    distinct = comb(lines, 2) if split else (quadratic_lines - lines) // 2
    answer = 1
    for k in range(n):
        if not split and k % 2:
            continue
        length = n - k
        cutoff = (length + 1) // 2
        slope_lifts = p**(d*(length - 1))
        repeated = slope_lifts
        for h in range(1, cutoff):
            pairs = slope_lifts * (p**(d*(length-h)) - p**(d*(length-h-1)))
            size = 2*p**(d*h)
            assert pairs % size == 0
            repeated += pairs // size
        answer += (p-1)*p**(length-1)*(distinct*slope_lifts**2 + lines*repeated)
    return answer


def ring_tables(p, n):
    elements = list(product(range(p), repeat=n))
    index = {digits: i for i, digits in enumerate(elements)}
    add, mul = [], []
    for a in elements:
        add.append([index[tuple((x+y) % p for x, y in zip(a, b))] for b in elements])
        mul.append([index[tuple(sum(a[j]*b[i-j] for j in range(i+1)) % p
                                for i in range(n))] for b in elements])
    return elements, index, add, mul


def check_binary_targets(p, n, elements, represented):
    """Test the normalized support criterion on every binary target, including misses."""
    depth_tables = {}
    for length in range(1, n+1):
        digits, index, add, mul = ring_tables(p, length)
        neg = [index[tuple(-c % p for c in u)] for u in digits]
        one = index[(1,) + (0,)*(length-1)]
        inverse = {i: next(j for j in range(len(digits)) if mul[i][j] == one)
                   for i, u in enumerate(digits) if u[0]}
        squares = {mul[i][i] for i in range(len(digits))}
        if p == 2:
            roots = [{add[mul[i][i]][mul[b][i]] for i in range(len(digits))}
                     for b in range(len(digits))]
        else:
            roots = None
        depth_tables[length] = index, add, mul, neg, inverse, squares, roots

    order = [next((k for k, c in enumerate(v) if c), n) for v in elements]
    for target in product(range(len(elements)), repeat=3):
        k = min(order[i] for i in target)
        if k == n:
            assert all(target in image for image in represented)
            continue
        index, add, mul, neg, inverse, squares, roots = depth_tables[n-k]
        a,b,c = [index[elements[i][k:]] for i in target]
        if a not in inverse:
            if c in inverse:
                a,c = c,a
            else:
                # Substitute (X, X+Y) to get a unit leading coefficient.
                a,b = add[add[a][b]][c], add[b][add[c][c]]
        b,c = mul[b][inverse[a]], mul[c][inverse[a]]
        if p == 2:
            disc = mul[b][b]
            results = (c in roots[b], not k % 2 and add[c][disc] in roots[b])
        else:
            disc = add[mul[b][b]][neg[add[add[c][c]][add[c][c]]]]
            ns = next(j for j in range(1,p) if j not in {i*i % p for i in range(p)})
            twist = index[(ns,) + (0,)*(n-k-1)]
            results = (disc in squares, not k % 2 and mul[disc][inverse[twist]] in squares)
        assert results == tuple(target in image for image in represented), (p,n,target)


def check_monic_ternary_targets(p, n, elements, index, add, mul, represented):
    """Check mixed coefficient constraints on normalized three-variable targets."""
    one = index[(1,) + (0,)*(n-1)]
    values = range(len(elements))
    orders = [next((i for i,c in enumerate(v) if c), n) for v in elements]
    tables = {length: ring_tables(p,length) for length in range(1,n+1)}
    squares = {mul[i][i] for i in values}
    if p != 2:
        ns = next(c for c in range(1,p) if c not in {i*i % p for i in range(p)})
        scale = index[(pow(ns,-1,p),) + (0,)*(n-1)]
        neg = [index[tuple(-c % p for c in v)] for v in elements]

    def rank_one(a,b,c):
        h = min(orders[a], orders[b], orders[c])
        if h == n:
            return True
        if not any(orders[j] == h and j in squares for j in (a,c)):
            return False
        _, smaller, _, times = tables[n-h]
        a,b,c = (smaller[elements[j][h:]] for j in (a,b,c))
        return times[a][c] == times[b][b]

    for b1,b2 in product(values, repeat=2):
        if p == 2:
            additive_image = {
                (add[mul[u][u]][mul[b1][u]], add[mul[b1][v]][mul[b2][u]],
                 add[mul[v][v]][mul[b2][v]]) for u,v in product(values, repeat=2)
            }
        for c11,c12,c22 in product(values,repeat=3):
            if p == 2:
                results = ((c11,c12,c22) in additive_image,
                           (add[c11][mul[b1][b1]],c12,add[c22][mul[b2][b2]]) in additive_image)
            else:
                a = add[mul[b1][b1]][neg[add[add[c11][c11]][add[c11][c11]]]]
                b = add[mul[b1][b2]][neg[add[c12][c12]]]
                c = add[mul[b2][b2]][neg[add[add[c22][c22]][add[c22][c22]]]]
                results = (rank_one(a,b,c), rank_one(mul[a][scale],mul[b][scale],mul[c][scale]))
            target = (one,b1,b2,c11,c12,c22)
            assert results == tuple(target in image for image in represented), (p,n,target)


def check(p, n, r):
    elements, index, add, mul = ring_tables(p, n)
    constants = [index[(c,) + (0,)*(n-1)] for c in range(p)]
    # Norm of a + theta*b. In odd characteristic theta^2 is a nonsquare.
    cross = constants[int(p == 2)]
    if p == 2:
        last = constants[1]
    else:
        squares = {c*c % p for c in range(p)}
        nonsquare = next(c for c in range(1, p) if c not in squares)
        last = constants[-nonsquare % p]
    pairs = [(i,j) for i in range(r) for j in range(i,r)]
    vectors = list(product(range(len(elements)), repeat=r))

    def form_pairs(a, b):
        return tuple(mul[a[i]][b[j]] if i == j else add[mul[a[i]][b[j]]][mul[a[j]][b[i]]]
                     for i,j in pairs)

    pure = {v: form_pairs(v,v) for v in vectors}
    split, norm = Counter(), set()
    for a in vectors:
        for b in vectors:
            mixed = form_pairs(a,b)
            split[mixed] += 1
            norm.add(tuple(add[add[x][mul[cross][y]]][mul[last][z]]
                           for x,y,z in zip(pure[a], mixed, pure[b])))
    for mode, sample in [(True, split), (False, norm)]:
        assert len(sample) == support_prediction(p,n,r,mode), (p,n,r,mode)
    if r == 2:
        check_binary_targets(p, n, elements, (split, norm))
    if r == 3:
        check_monic_ternary_targets(p,n,elements,index,add,mul,(split,norm))
    if r >= 2:
        for k in range(n):
            power = index[tuple(int(i == k) for i in range(n))]
            target = tuple(power if ij == (0,1) else 0 for ij in pairs)
            assert split[target] == 2*(k+1)*(p-1)*p**(n-1+(r-1)*k)
            # Check full group orbits directly on small singular examples.
            if p**(n*r) <= 64:
                units = [j for j,u in enumerate(elements) if u[0]]
                inv = {g: next(h for h in units if mul[g][h] == constants[1]) for g in units}
                unseen = {(a,b) for a in vectors for b in vectors if form_pairs(a,b) == target}
                count = 0
                while unseen:
                    a,b = next(iter(unseen))
                    for g in units:
                        x = tuple(mul[g][v] for v in a)
                        y = tuple(mul[inv[g]][v] for v in b)
                        unseen.discard((x,y))
                        unseen.discard((y,x))
                    count += 1
                assert count == p**((r-1)*k)*sum(p**min(i,k-i) for i in range(k+1))
    print(f"p={p} N={n} r={r}: split {len(split)}, nonsplit {len(norm)}")


if __name__ == "__main__":
    for args in [(2,1,3),(2,2,3),(2,3,2),(2,4,2),(2,5,2),(2,3,3),
                 (3,1,3),(3,2,2),(3,2,3),(3,3,2),(5,2,2)]:
        check(*args)
