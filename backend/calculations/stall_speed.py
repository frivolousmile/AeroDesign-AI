import math


def calculate_stall_speed(mass, air_density, wing_area, cl_max):
    """
    Calculate Stall Speed

    Formula:
    Vs = sqrt((2 × Weight) / (rho × S × CLmax))
    """

    if mass <= 0:
        raise ValueError("Mass must be greater than zero.")

    if air_density <= 0:
        raise ValueError("Air density must be greater than zero.")

    if wing_area <= 0:
        raise ValueError("Wing area must be greater than zero.")

    if cl_max <= 0:
        raise ValueError("CLmax must be greater than zero.")

    weight = mass * 9.81

    stall_speed = math.sqrt(
        (2 * weight) /
        (air_density * wing_area * cl_max)
    )

    return stall_speed