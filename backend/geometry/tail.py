def calculate_tail_geometry(wing_area, wingspan):
    """
    Calculate preliminary horizontal and vertical tail geometry.

    These are preliminary sizing assumptions for the prototype.
    """

    if wing_area <= 0:
        raise ValueError("Wing area must be greater than zero.")

    if wingspan <= 0:
        raise ValueError("Wingspan must be greater than zero.")

    # Preliminary assumptions
    horizontal_tail_area = 0.20 * wing_area
    vertical_tail_area = 0.10 * wing_area

    horizontal_tail_span = 0.40 * wingspan
    vertical_tail_height = 0.20 * wingspan

    return {
        "horizontal_tail_area": horizontal_tail_area,
        "vertical_tail_area": vertical_tail_area,
        "horizontal_tail_span": horizontal_tail_span,
        "vertical_tail_height": vertical_tail_height
    }