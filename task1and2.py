"""Tasks 1 & 2: test the routine on a known integral, then compare with SciPy."""
import math

from scipy.integrate import quad

from trapezoid import trapezoid

f, a, b = math.sin, 0.0, math.pi     # exact: integral of sin(x) on [0, pi] = 2
EXACT = 2.0

# ---- Task 1: the routine ---------------------------------------------------
n = 10
I, h, bracket = trapezoid(f, a, b, n)
print("\n\nTASK 1 - Composite trapezoidal rule\n")
print(f"  Integrand : sin(x) on [{a}, {b:.6f}]")
print(f"  n         : {n}")
print(f"  h         : {h:.6f}")
print(f"  Bracket   : {bracket:.6f}")
print(f"  Integral  : {I:.8f}")
print(f"  Exact     : {EXACT:.8f}   (error = {abs(I - EXACT):.2e})")

# ---- Task 2: comparison with the library -----------------------------------
lib, lib_err = quad(f, a, b)
print("\n\nTASK 2 - Comparison with scipy.integrate.quad")
print(f"  quad value = {lib:.10f}  (estimated error {lib_err:.1e})\n")
header = f"  {'n':>5} | {'Trapezoid':>12} | {'quad':>12} | {'|Diff|':>10} | {'% Diff':>9}"
print(header)
print("  " + "-" * (len(header) - 2))
for n in (4, 8, 16, 32, 64):
    I, *_ = trapezoid(f, a, b, n)
    diff = abs(I - lib)
    print(
        f"  {n:>5} | {I:>12.8f} | {lib:>12.8f} | {diff:>10.2e} | {100 * diff / lib:>8.4f}%")
