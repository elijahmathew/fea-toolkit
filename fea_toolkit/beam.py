
"""Euler–Bernoulli beam utilities (small deflection).

Conventions:
- SI units (N, m, Pa).
- x measured from the left end (0 <= x <= L).
- Functions return deflection y(x) [m].
"""
import numpy as np
import matplotlib.pyplot as plt

def cantilever_end_load_deflection(x, L, P, E, I):
    """Deflection for a cantilever beam (fixed at x=0) with end load P at x=L.
    y(x) = P x^2 (3L - x) / (6 E I)
    """
    x = np.asarray(x, dtype=float)
    return P * x**2 * (3*L - x) / (6 * E * I)

def cantilever_udl_deflection(x, L, w, E, I):
    """Deflection for a cantilever with uniform load w [N/m].
    y(x) = w x^2 (6L^2 - 4L x + x^2) / (24 E I)
    """
    x = np.asarray(x, dtype=float)
    return w * x**2 * (6*L**2 - 4*L*x + x**2) / (24 * E * I)

def simply_supported_udl_deflection(x, L, w, E, I):
    """Deflection for a simply supported beam with uniform load w [N/m].
    y(x) = w x (L**3 - 2 L x**2 + x**3) / (24 E I)
    """
    x = np.asarray(x, dtype=float)
    return w * x * (L**3 - 2*L*x**2 + x**3) / (24 * E * I)

def plot_deflection(deflection_fn, L, args, n=200, title="Beam Deflection"):
    """Plot deflection shape for 0..L using deflection_fn(x, L, *args, E, I)."""
    x = np.linspace(0, L, n)
    y = deflection_fn(x, L, *args)
    plt.figure()
    plt.plot(x, y)  # do not set colors per tool guidance
    plt.xlabel("x [m]"); plt.ylabel("deflection y(x) [m]"); plt.title(title)
    plt.grid(True)
    return x, y
