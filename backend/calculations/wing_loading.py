def calculate_wing_loading(mtow, wing_area):
    """
    Calculate Wing Loading

    Formula:
    Wing Loading = MTOW / Wing Area
    """

    if wing_area <= 0:
        raise ValueError("Wing area must be greater than zero.")

    return mtow / wing_area