"""Composite trapezoidal rule: I = (h/2) * [f0 + 2(f1 + ... + f[n-1]) + fn]."""


def trapezoid_ordinates(y, h):
    """Integrate equally spaced ordinates y[0..n] with strip width h.

    Returns (integral, weighted_bracket).
    """
    bracket = y[0] + y[-1] + 2 * sum(y[1:-1])
    return h / 2 * bracket, bracket


def trapezoid(f, a, b, n):
    """Integrate f over [a, b] with n strips.

    Returns (integral, h, weighted_bracket).
    """
    h = (b - a) / n
    y = [f(a + i * h) for i in range(n + 1)]
    integral, bracket = trapezoid_ordinates(y, h)
    return integral, h, bracket
