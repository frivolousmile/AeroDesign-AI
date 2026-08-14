def calculate_fuselage_geometry(wingspan):
    """
    Calculate basic fuselage geometry.

    This is a preliminary sizing assumption.
    Fuselage length is estimated as 75% of wingspan.
    """

    if wingspan <= 0:
        raise ValueError("Wingspan must be greater than zero.")

    fuselage_length = 0.75 * wingspan

    return {
        "fuselage_length": fuselage_length
    }