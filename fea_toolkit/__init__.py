
"""FEA Toolkit
Lightweight educational tools for basic structural analysis.

Modules:
- materials: Common materials and helper for Young's modulus.
- beam: Euler–Bernoulli beam deflection utilities + plotting.
- truss: Minimal 2D truss FEM solver.
"""
from . import materials, beam, truss
__all__ = ["materials", "beam", "truss"]
