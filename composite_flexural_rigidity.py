def calculate_flexural_rigidity(layers, diameter):
    """Calculate the flexural rigidity for composite materials with multiple layers using the superposition principle.

    Args:
        layers (list of tuples): Each tuple contains (thickness, modulus_of_elasticity) for each layer.
        diameter (float): The diameter of the beam.

    Returns:
        float: The flexural rigidity of the composite material.
    """
    total_rigidity = 0
    for thickness, modulus in layers:
        # Calculate the second moment of area for the layer
        second_moment_area = (diameter ** 4) / 64  # For circular cross-section
        # Calculate flexural rigidity of the layer
        rigidity = modulus * second_moment_area / thickness  # Simplified formula
        total_rigidity += rigidity
    return total_rigidity

# Example usage:
if __name__ == '__main__':
    layers = [(0.5, 200e9), (0.3, 150e9)]  # Thickness in meters, modulus in Pascals
    diameter = 0.1  # Diameter in meters
    flexural_rigidity = calculate_flexural_rigidity(layers, diameter)
    print(f'Flexural Rigidity: {flexural_rigidity} N*m^2')