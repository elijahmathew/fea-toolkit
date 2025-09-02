
"""Common materials with approximate Young's modulus values (SI units)."""
MATERIALS = {
    "Aluminum 6061-T6": 69e9,
    "Steel A36": 200e9,
    "Titanium Grade 5": 114e9,
    "Carbon Fiber (uni dir.)": 150e9,  # very approximate
    "PLA": 3.5e9,
    "ABS": 2.1e9,
}

def youngs(modulus_or_key):
    """Return Young's modulus [Pa]. Accepts a float or material name key."""
    if isinstance(modulus_or_key, (int, float)):
        return float(modulus_or_key)
    if modulus_or_key in MATERIALS:
        return MATERIALS[modulus_or_key]
    raise KeyError(f"Unknown material '{modulus_or_key}'. Known: {list(MATERIALS)}")
