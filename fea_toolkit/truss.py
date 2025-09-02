
"""Minimal 2D truss FEM solver.

Usage:
- Define nodes as {id: (x, y)}.
- Define elements as list of (n1, n2, A, E).
- Fixities as dict {dof_index: 0} where dof_index maps as 2*node_id, 2*node_id+1.
- Loads as dict {dof_index: value}.
Returns nodal displacements and member forces.
"""
import numpy as np

def assemble(nodes, elements):
    n_dof = 2*len(nodes)
    K = np.zeros((n_dof, n_dof))
    for (n1, n2, A, E) in elements:
        x1, y1 = nodes[n1]; x2, y2 = nodes[n2]
        L = ((x2-x1)**2 + (y2-y1)**2)**0.5
        c = (x2-x1)/L; s = (y2-y1)/L
        k = (A*E/L) * np.array([[ c*c,  c*s, -c*c, -c*s],
                                 [ c*s,  s*s, -c*s, -s*s],
                                 [-c*c, -c*s,  c*c,  c*s],
                                 [-c*s, -s*s,  c*s,  s*s]])
        dof = [2*n1, 2*n1+1, 2*n2, 2*n2+1]
        for i in range(4):
            for j in range(4):
                K[dof[i], dof[j]] += k[i, j]
    return K

def solve(nodes, elements, loads, fixities):
    n_dof = 2*len(nodes)
    K = assemble(nodes, elements)
    F = np.zeros(n_dof)
    for dof, val in loads.items():
        F[dof] = val
    # Apply boundary conditions via elimination
    free = np.array([i for i in range(n_dof) if i not in fixities])
    Kff = K[np.ix_(free, free)]
    Ff = F[free]
    uf = np.linalg.solve(Kff, Ff) if len(free) else np.array([])
    u = np.zeros(n_dof)
    u[free] = uf
    # Member axial forces
    forces = []
    for (n1, n2, A, E) in elements:
        x1, y1 = nodes[n1]; x2, y2 = nodes[n2]
        L = ((x2-x1)**2 + (y2-y1)**2)**0.5
        c = (x2-x1)/L; s = (y2-y1)/L
        dof = [2*n1, 2*n1+1, 2*n2, 2*n2+1]
        ue = u[dof]
        T = np.array([-c, -s, c, s])
        axial = (E*A/L) * T.dot(ue)
        forces.append(axial)
    return u.reshape((-1,2)), np.array(forces)
