# Offshore Pipeline Flexural Rigidity Calculation

"""
This script calculates the flexural rigidity for an offshore pipeline consisting of three layers:
- Steel pipe
- Anti-corrosion coating
- Concrete coating
"""

import math

# Dimensions (in meters)
# Set your specific values for the diameters and thicknesses
D_steel = 0.1  # Outer diameter of the steel pipe
thickness_steel = 0.01  # Thickness of the steel pipe
D_coating = D_steel + 2 * thickness_steel  # Outer diameter including the coating
thickness_coating = 0.005  # Thickness of the anti-corrosion coating
thickness_concrete = 0.02  # Thickness of the concrete coating

# Calculate moment of inertia for each layer
I_steel = (math.pi / 64) * ((D_steel ** 4) - ((D_steel - 2 * thickness_steel) ** 4))
I_coating = (math.pi / 64) * ((D_coating ** 4) - ((D_coating - 2 * thickness_coating) ** 4))
I_concrete = (math.pi / 64) * ((D_coating + 2 * thickness_concrete) ** 4) - I_coating

# Flexural rigidity (EI) for each layer
E_steel = 210e9  # Steel modulus of elasticity in Pascals
E_coating = 2e9   # Anti-corrosion coating modulus of elasticity in Pascals
E_concrete = 25e9  # Concrete modulus of elasticity in Pascals
EI_steel = E_steel * I_steel
EI_coating = E_coating * I_coating
EI_concrete = E_concrete * I_concrete

# Total flexural rigidity
EI_total = EI_steel + EI_coating + EI_concrete

print(f'The total flexural rigidity of the offshore pipeline is: {EI_total:.2e} N*m^2')