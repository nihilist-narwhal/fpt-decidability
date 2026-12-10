"""Check both lower-ray Artin–Schreier translations over a rational F2-field."""

from pathlib import Path
from fractions import Fraction
import re

from sympy import GF
from sympy.polys.fields import field


def main():
    _, t, x, a = field("t,x,a", GF(2))
    # t^32 = D, a = ell; eliminate S from X^5 = 1 + ell^2 S.
    B = 1 + x**5
    S = B / a**2
    K = a**3 * S
    J = K / t**16
    Z = S + 1
    G = 1 + a**5 * S**2

    source = Path(__file__).resolve().parents[1] / "QUINTIC_TRANSITION_RECTANGLE.md"
    original = 0
    for line in source.read_text().splitlines():
        if re.match(r"^\|\d", line):
            _, weight, terms, *_ = line.split("|")
            t_exp = Fraction(weight) * 32
            assert t_exp.denominator == 1
            for i, j in re.findall(r"\((\d+),(\d+)\)", terms):
                original += t**int(t_exp) * x**int(i) * J**int(j)

    def wp(v):
        return v**2 + v

    # First center and square removals, including the pure X^8 and X^4 packets.
    shift = (t**48*x*a**6*S**2*Z*(1+a) + t**32/x*B*G*(1+a)
             + t**24*x**3*B + t**12*x**4 + t**6*x**2 + t**3*x
             + t**16*x**2 + t**8*x)
    C = t**96*x**2*a**14*S**4
    Q = t**80*a**15*S**5
    linear = t**64/x**2*a**6*S**2*G**2
    pre_pure = (t**48*(x**16*a**9*S**3 + x*a**7*S**2)
                + t**32*(B/x*(B+a**5*S**2) + a**3*S*(G/x+x**9)) + t**8*x)
    first = C*Z**3 + Q*Z**2 + linear*Z + pre_pure
    assert original + wp(shift) == first

    e0 = t**-16*a**-4
    E = e0*G/(x**2*S)
    H = Z + E
    assert C*E**2 == linear
    assert C*E + Q == t**80*a**10*S**3
    assert Q*E**2 + t**48*(x**16*a**9*S**3 + x*a**7*S**2) == t**48/x**4*a**7*S**2*Z
    assert S == S**2 + S*H + e0/x**2 + e0/x**2*a**5*S**2
    second_shift = t**40*a**5*S*(S+t**-8*a**-2/x)*H
    final_pure = (t**32*(a**3*S*x**9 + B/x*(B+a**5*S**2)
                         + a**3*S*G*B/x**6) + t**8*x)
    second = (
        (C + t**80*a**10*S**3)*H**3 + t**64*a**11*S**4/x**2*H**2
        + t**48/x**4*a**7*S**2*H + second_shift + final_pure
    )
    assert first + wp(second_shift) == second
    print("Verified both lower-ray surface equations and four coefficient identities.")


if __name__ == "__main__":
    main()
