def calculate_fuselage_geometry(
    wingspan,
    fuselage_radius=0.5,
    nose_length_ratio=0.18,
    tail_length_ratio=0.30
):
    """
    Calculate multi-segment fuselage geometry: nose cone,
    constant-diameter cabin section, and tapered tail cone.

    This replaces the old single-capsule approximation with
    proportions closer to a real aircraft fuselage.

    fuselage_length is still estimated as 75% of wingspan
    (unchanged preliminary sizing assumption).

    nose_length_ratio: fraction of fuselage_length used for the
        nose cone (typically 0.15 - 0.20 for GA aircraft).
    tail_length_ratio: fraction of fuselage_length used for the
        tapering tail cone (typically 0.25 - 0.35).
    """

    if wingspan <= 0:
        raise ValueError("Wingspan must be greater than zero.")

    if fuselage_radius <= 0:
        raise ValueError("Fuselage radius must be greater than zero.")

    if not (0 < nose_length_ratio < 1):
        raise ValueError("Nose length ratio must be between 0 and 1.")

    if not (0 < tail_length_ratio < 1):
        raise ValueError("Tail length ratio must be between 0 and 1.")

    if nose_length_ratio + tail_length_ratio >= 1:
        raise ValueError(
            "Nose and tail length ratios combined must be less than 1 "
            "(there must be room left for the cabin section)."
        )

    fuselage_length = 0.75 * wingspan

    nose_length = nose_length_ratio * fuselage_length
    tail_length = tail_length_ratio * fuselage_length
    cabin_length = fuselage_length - nose_length - tail_length

    # Tail cone tapers down to a small, non-zero tip radius
    # rather than a sharp point (more realistic, avoids a
    # degenerate zero-radius geometry).
    tail_tip_radius = 0.15 * fuselage_radius

    return {
        "fuselage_length": fuselage_length,
        "fuselage_radius": fuselage_radius,
        "nose_length": nose_length,
        "cabin_length": cabin_length,
        "tail_length": tail_length,
        "tail_tip_radius": tail_tip_radius
    }
