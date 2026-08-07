def calculate_lift(air_density, velocity, wing_area, lift_coefficient):
    """
    Calculate Lift

    Formula:
    Lift = 0.5 × Air Density × Velocity² × Wing Area × Lift Coefficient
    """

    if air_density <= 0:
        raise ValueError("Air density must be greater than zero.")

    if velocity < 0:
        raise ValueError("Velocity cannot be negative.")

    if wing_area <= 0:
        raise ValueError("Wing area must be greater than zero.")

    if lift_coefficient <= 0:
        raise ValueError("Lift coefficient must be greater than zero.")

    lift = 0.5 * air_density * (velocity ** 2) * wing_area * lift_coefficient

    return lift