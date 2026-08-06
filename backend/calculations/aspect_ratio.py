def calculate_aspect_ratio(wingspan, wing_area):
    """
    Calculate Aspect Ratio

    Formula:
    Aspect Ratio = (Wing Span²) / Wing Area
    """

    if wing_area <= 0:
        raise ValueError("Wing area must be greater than zero.")

    return (wingspan ** 2) / wing_area