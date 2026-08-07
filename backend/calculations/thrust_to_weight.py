def calculate_thrust_to_weight_ratio(thrust, mass):
    """
    Calculate Thrust-to-Weight Ratio

    Formula:
    T/W = Thrust / Weight

    Weight = Mass × 9.81
    """

    # Validation
    if mass <= 0:
        raise ValueError("Mass must be greater than zero.")

    if thrust < 0:
        raise ValueError("Thrust cannot be negative.")

    # Convert mass to weight
    weight = mass * 9.81

    # Calculate ratio
    return thrust / weight