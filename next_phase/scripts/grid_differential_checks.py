"""Exact incidence ranks and the unique Laurent determinant term on a grid."""


def rank_binary(rows):
    pivots = {}
    for row in rows:
        while row:
            index = row.bit_length() - 1
            if index not in pivots:
                pivots[index] = row
                break
            row ^= pivots[index]
    return len(pivots)


def check_incidence(n):
    for mask in range(1 << n) if n <= 9 else [0, 1, (1 << n) - 1]:
        rows = []
        neighbors_of_nonzero = 0
        runs = 0
        for i in range(n):
            j = (i + 1) % n
            left = (mask >> i) & 1
            right = (mask >> j) & 1
            rows.append((left << j) ^ (right << i))
            if left and not right:
                neighbors_of_nonzero |= 1 << j
            if right and not left:
                neighbors_of_nonzero |= 1 << i
                runs += 1
        expected = mask.bit_count() - runs + neighbors_of_nonzero.bit_count()
        if mask == (1 << n) - 1:
            expected -= 1
        assert rank_binary(rows) == expected


def check_unique_term(n, q):
    selected = [(-d) % n for d in range(n)]
    for d in range(n):
        i = selected[d]
        residue = tuple((-int(v == i) - int(v == (i+1) % n)) % q
                        for v in range(n))
        matching = []
        for edge in range(n):
            candidate = tuple((-int(v == edge) - int(v == (edge+1) % n)) % q
                              for v in range(n))
            if candidate == residue:
                matching.append(edge)
        assert matching == [i]
        corners = [((d-1) % n, i), (d, i), (d, (i+1) % n),
                   ((d+1) % n, (i+1) % n)]
        assert [(c, v) for c, v in corners if selected[c] == v] == [(d, i)]


if __name__ == "__main__":
    for size in [1, 2, 3, 4, 5, 6, 7, 8, 9, 16, 32]:
        check_incidence(size)
        if size >= 4 and size % 2 == 0:
            for power in [2, 4, 8, 32]:
                check_unique_term(size, power)
    print("Verified cycle ranks and the unique even-grid determinant term.")
