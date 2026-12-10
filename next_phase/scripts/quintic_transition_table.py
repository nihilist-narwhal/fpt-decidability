"""Rebuild both transition supports from the original characteristic-two quintic."""

from fractions import Fraction
from pathlib import Path
import re

from two_hidden_quintic_checks import symbols


def reduce_terms(polynomial):
    """Discard base constants and peel exact squares, allowing fractional scales."""
    result = set()
    for d, i, j, unused in polynomial:
        assert unused == 0
        if not (i or j):
            continue
        a = Fraction(d, 2)  # The scale symbol is sqrt(D), D=b^(1/40).
        while i % 2 == j % 2 == 0:
            a, i, j = a/2, i//2, j//2
        result.symmetric_difference_update([(a, i, j)])
    return result


def table_columns():
    columns = [set(), set()]
    source = Path(__file__).resolve().parents[1] / "QUINTIC_TRANSITION_RECTANGLE.md"
    for line in source.read_text().splitlines():
        if re.match(r"^\|\d", line):
            _, scale, first, second, _ = line.split("|")
            for column, field in zip(columns, (first, second), strict=True):
                for i, j in re.findall(r"\((\d+),(\d+)\)", field):
                    column.add((Fraction(scale), int(i), int(j)))
    assert all(columns)
    return columns


def check():
    d, x, fiber, _ = symbols()
    one = d**0
    u, b = d**-2*x, d**80
    fiber_at_center = fiber + x**7 + x**2
    for expected, h in zip(table_columns(), (fiber_at_center, fiber_at_center+d**-1),
                           strict=True):
        z = one + u**4 + u**6 + d**-14*h
        assert reduce_terms(b*(z+u**16*z**3+z**5)) == expected
    print("Rebuilt both transition tables directly from the original quintic.")


if __name__ == "__main__":
    check()
