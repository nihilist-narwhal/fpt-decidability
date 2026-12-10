"""Exhaust the integral mixed cubic and the threshold obstructions modulo t^8."""
import numpy as np


def times(series, multiplier):
    """Truncated multiplication, also for a row array of series."""
    result = np.zeros_like(series)
    for i, digit in enumerate(multiplier):
        if digit and i < series.shape[-1]:
            result[..., i:] += digit * series[..., :series.shape[-1]-i]
    return result % 3


def check(a, ell, sign, s):
    n = 8
    b = 3-a
    weights = 3 ** np.arange(n)
    digits = (np.arange(3**n)[:, None] // weights) % 3
    v = np.where(digits.any(axis=1), digits.astype(bool).argmax(axis=1), np.inf)
    lead = digits[np.arange(len(digits)), digits.astype(bool).argmax(axis=1)]
    cubes = np.zeros_like(digits)
    cubes[:, ::3] = digits[:, :cubes[:, ::3].shape[1]]
    # Nonmonomial principal coefficients and mixed coefficient, all with known leading units.
    A = [0]*a + [2, 1]
    B = [0]*b + [1, 2]
    lam = [0]*ell + [sign, 1]
    wp = cubes.copy()
    if s is not None:
        wp = (wp - times(digits, [0]*(2*s) + [1])) % 3
    z_values = np.unique(wp @ weights)
    D = np.inf if s is None else 3*s

    # Omitted input digits change no output modulo t^n. Their critical
    # thresholds are >= n, or may only move an x-linear/quadratic tie to
    # the same quadratic obstruction already represented with x=0.
    width = max(n-ell, (n-min(a,b)+2)//3)
    size = 3**width
    xy_image = np.zeros(3**n, dtype=bool)
    cert = np.zeros(3**n, dtype=bool)
    by = times(cubes[:size], B)
    beta = v[:size]
    for i, x in enumerate(digits[:size]):
        alpha = v[i]
        left = times(cubes[i], A)
        mixed_multiplier = times(times(x, x), lam)
        output = (-left - by - times(digits[:size], mixed_multiplier)) % 3
        xy_image[output @ weights] = True
        # Compare twice the four thresholds so half-integral ties stay exact.
        levels = np.stack(np.broadcast_arrays(2*D, 3*(ell+2*alpha)-b,
                                               3*(ell+alpha+beta)-a, 6*(ell+beta)-4*a))
        low = levels.min(axis=0)
        for vertex in range(4):
            eligible = (low == levels[vertex]) & (low < 2*n) & ((levels == low).sum(axis=0) == 1)
            if vertex == 1:
                eligible &= (sign * lead[i]**2 + B[b]) % 3 == 0
            if vertex == 2:
                eligible &= (sign * lead[i] * lead[:size] - A[a]) % 3 == 0
            for twice in np.unique(low[eligible]):
                if twice < 0 or twice % 2:
                    continue
                h = int(twice)//2
                at = np.flatnonzero(eligible & (low == twice))
                original = output[at, :h+1] @ weights[:h+1]
                # In the quadratic case r starts with -lambda^3*y^3/A^2.
                offsets = [-sign*lead[at]] if vertex == 3 else [1, 2]
                for offset in offsets:
                    prefix = (original + 3**h * offset) % (3**(h+1))
                    cert.reshape(-1, 3**(h+1))[:, np.unique(prefix)] = True

    def translate_by_z(mask):
        result = np.zeros_like(mask)
        for z in digits[z_values]:
            result[((digits[mask] + z) % 3) @ weights] = True
        return result

    attained = translate_by_z(xy_image)
    excluded = translate_by_z(cert)
    assert np.array_equal(excluded, ~attained), (a, ell, sign, s)
    return int(excluded.sum())


if __name__ == "__main__":
    cases = [(a, ell, sign, s) for a in (1, 2) for ell in (2, 3, 4, 7)
             for sign in (1, 2) for s in (None, 2, 3)]
    excluded = sum(check(*case) for case in cases)
    print(f"{len(cases)} cases, {len(cases)*3**8} targets, {excluded} certified misses; all matched.")
