def calculate_rate_of_climb(thrust, drag, velocity, mass):
    """
    Calculate Rate of Climb (ROC)

    Formula:
    ROC = ((Thrust - Drag) × Velocity) / Weight
    """

    if mass <= 0:
        raise ValueError("Mass must be greater than zero.")

    if thrust < 0:
        raise ValueError("Thrust cannot be negative.")

    if drag < 0:
        raise ValueError("Drag cannot be negative.")

    if velocity < 0:
        raise ValueError("Velocity cannot be negative.")

    weight = mass * 9.81

    roc = ((thrust - drag) * velocity) / weight

    return roc