
# FEA Toolkit

Lightweight educational tools for basic structural analysis in **Python** (with a simple MATLAB script included).
Great for quick demos: beam deflection plots and tiny 2D truss problems.

## Features
- Euler–Bernoulli beam deflection utilities + plotting
- Minimal 2D truss FEM solver (assemble K, apply BCs, solve, report axial forces)
- Common materials dictionary for Young's modulus
- Example scripts for both beam and truss

## Install (local dev)
```bash
# From repo root
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -U pip
# No external deps beyond matplotlib and numpy (often preinstalled in scientific envs)
pip install numpy matplotlib
```

## Quick Start

### Beam (simply supported with uniform load)
```python
from fea_toolkit import beam, materials
E = materials.youngs("Steel A36"); I = 8.333e-6  # m^4
L = 2.0; w = 1000.0  # N/m
beam.plot_deflection(lambda x,L: beam.simply_supported_udl_deflection(x, L, w, E, I),
                    L, args=(), title="Simply supported beam, UDL")
import matplotlib.pyplot as plt; plt.show()
```

### Truss (tiny 2D triangle example)
```python
from fea_toolkit import truss, materials
E = materials.youngs("Aluminum 6061-T6"); A = 1e-4
nodes = {0:(0,0), 1:(1,0), 2:(0.5,0.866)}
elements = [(0,1,A,E),(1,2,A,E),(2,0,A,E)]
fixities = {0:0, 1:0, 3:0}
loads = {5:-1000}
u, forces = truss.solve(nodes, elements, loads, fixities)
print(u); print(forces)
```

## Repo Structure
```
fea-toolkit/
├── fea_toolkit/
│   ├── __init__.py
│   ├── materials.py
│   ├── beam.py
│   └── truss.py
├── examples/
│   ├── example_beam.py
│   └── example_truss.py
└── README.md
```

## MATLAB (bonus)
There is also a simple MATLAB script for a cantilever beam deflection plot in `matlab/beam_deflection.m`.

## License
MIT
