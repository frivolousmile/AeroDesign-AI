import math


def calculate_wing_geometry(
    wing_area,
    wingspan,
    taper_ratio=0.4,
    sweep_angle_deg=5.0
):
    """
    Calculate realistic wing geometry using standard
    trapezoidal wing planform formulas.

    taper_ratio (lambda) = tip_chord / root_chord
        Typical values: 0.3 - 0.5 for GA/light aircraft,
        closer to 1.0 for rectangular (unswept, high-lift) wings.

    sweep_angle_deg = leading-edge sweep angle in degrees.
        0 for straight wings, higher for faster/jet aircraft.

    Formulas:
        mean_aerodynamic_chord (approx) = 2/3 * root_chord *
            (1 + taper_ratio + taper_ratio^2) / (1 + taper_ratio)
        root_chord = (2 * wing_area) / (wingspan * (1 + taper_ratio))
        tip_chord = root_chord * taper_ratio
        sweep_offset = (wingspan / 2) * tan(sweep_angle_rad)
            -> how far back the tip leading edge sits vs the root
    """

    if wing_area <= 0:
        raise ValueError("Wing area must be greater than zero.")

    if wingspan <= 0:
        raise ValueError("Wingspan must be greater than zero.")

    if not (0 < taper_ratio <= 1):
        raise ValueError("Taper ratio must be between 0 (exclusive) and 1 (inclusive).")

    if not (0 <= sweep_angle_deg < 90):
        raise ValueError("Sweep angle must be between 0 and 90 degrees.")

    # Average chord (kept for backward compatibility with old API consumers)
    average_chord = wing_area / wingspan

    # Root & tip chord from trapezoidal wing planform area formula
    root_chord = (2 * wing_area) / (wingspan * (1 + taper_ratio))
    tip_chord = root_chord * taper_ratio

    # Mean Aerodynamic Chord (MAC) - standard aerospace formula
    mean_aerodynamic_chord = (
        (2 / 3) * root_chord *
        (1 + taper_ratio + taper_ratio ** 2) /
        (1 + taper_ratio)
    )

    # How far the tip leading edge is swept back relative to the root
    sweep_angle_rad = math.radians(sweep_angle_deg)
    sweep_offset = (wingspan / 2) * math.tan(sweep_angle_rad)

    return {
        "wing_area": wing_area,
        "wingspan": wingspan,
        "average_chord": average_chord,
        "root_chord": root_chord,
        "tip_chord": tip_chord,
        "mean_aerodynamic_chord": mean_aerodynamic_chord,
        "taper_ratio": taper_ratio,
        "sweep_angle_deg": sweep_angle_deg,
        "sweep_offset": sweep_offset
    }
