def calculate_wing_geometry(wing_area, wingspan):
    """
    Calculate basic wing geometry.

    Formula:
    Average Chord = Wing Area / Wingspan
    """

    if wing_area <= 0:
        raise ValueError("Wing area must be greater than zero.")

    if wingspan <= 0:
        raise ValueError("Wingspan must be greater than zero.")

    chord = wing_area / wingspan

    return {
        "wing_area": wing_area,
        "wingspan": wingspan,
        "average_chord": chord
    }