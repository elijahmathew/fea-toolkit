
from fea_toolkit import truss, materials
E = materials.youngs("Aluminum 6061-T6")
A = 1e-4  # m^2
nodes = {0:(0,0), 1:(1,0), 2:(0.5,0.866)}  # equilateral triangle, side=1 m
elements = [(0,1,A,E),(1,2,A,E),(2,0,A,E)]
# Fix node 0 (both DOF) and node 1 in y
fixities = {0:0, 1:0, 3:0}
# Load 1000 N downward at node 2 in y
loads = {5:-1000}
u, forces = truss.solve(nodes, elements, loads, fixities)
print("Displacements (m):\n", u)
print("Member axial forces (N):\n", forces)
