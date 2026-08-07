def calculate_drag(air_density, velocity, wing_area, drag_coefficient):
    """
    Calculate Drag Force

    Formula:
    Drag = 0.5 × Air Density × Velocity² × Wing Area × Drag Coefficient
    """

    if air_density <= 0:
        raise ValueError("Air density must be greater than zero.")

    if velocity < 0:
        raise ValueError("Velocity cannot be negative.")

    if wing_area <= 0:
        raise ValueError("Wing area must be greater than zero.")

    if drag_coefficient <= 0:
        raise ValueError("Drag coefficient must be greater than zero.")

    drag = (
        0.5
        * air_density
        * (velocity ** 2)
        * wing_area
        * drag_coefficient
    )

    return drag