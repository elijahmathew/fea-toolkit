
from fea_toolkit import beam, materials
E = materials.youngs("Steel A36"); I = 8.333e-6  # m^4 (e.g., 50x100 mm rectangle ~ rough)
L = 2.0  # meters
w = 1000.0  # N/m
beam.plot_deflection(lambda x,L: beam.simply_supported_udl_deflection(x, L, w, E, I),
                    L, args=(), title="Simply supported beam, UDL")
# Show plot when run as a script
import matplotlib.pyplot as plt; plt.show()
