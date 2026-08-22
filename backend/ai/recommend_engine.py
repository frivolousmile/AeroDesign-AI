"""
AeroDesign-AI recommendation engine.

Generates 3 candidate wing configurations spanning a spectrum from
"high speed / compact wing" to "high efficiency / large wing", runs
each through the existing performance + geometry calculation pipeline,
and recommends the one that best matches the user's stated priority.

This is a rule-based sizing heuristic (typical wing loading and
aspect ratio ranges for light aircraft), not a trained ML model -
consistent with this project's "preliminary sizing assumption"
approach used elsewhere (fuselage length, tail sizing, etc).

DRAG MODEL NOTE:
Straight lift/drag from the base formulas (L = 0.5*rho*V^2*S*CL,
D = 0.5*rho*V^2*S*CD) always collapses to a constant CL/CD ratio
regardless of wing size, because both scale identically with S.
That makes wing configuration comparisons meaningless on its own.
To make the comparison actually reflect the aspect-ratio trade-off,
this module adds the standard induced-drag term to the user's
input drag coefficient (treated as parasite/profile drag, CD0):

    CD_total = CD0 + CL^2 / (pi * e * AspectRatio)

using an assumed Oswald efficiency factor e = 0.8 (typical for a
simple light-aircraft estimate). Higher aspect ratio => lower
induced drag => better lift-to-drag ratio, which is the real
aerodynamic reason high-AR wings (like gliders) are more efficient.
"""

import math

from calculations.wing_loading import calculate_wing_loading
from calculations.aspect_ratio import calculate_aspect_ratio
from calculations.thrust_to_weight import calculate_thrust_to_weight_ratio
from calculations.lift import calculate_lift
from calculations.stall_speed import calculate_stall_speed
from calculations.rate_of_climb import calculate_rate_of_climb
from calculations.drag import calculate_drag
from geometry.wing import calculate_wing_geometry
from geometry.fuselage import calculate_fuselage_geometry
from geometry.tail import calculate_tail_geometry


OSWALD_EFFICIENCY = 0.8

# Three candidate configurations spanning the design spectrum.
# wing_loading (kg/m^2) and aspect_ratio are typical light-aircraft
# preliminary sizing values.
DESIGN_TEMPLATES = [
    {
        "name": "Design A - High Speed",
        "wing_loading": 100,
        "aspect_ratio": 6,
        "taper_ratio": 0.5,
        "sweep_angle_deg": 15
    },
    {
        "name": "Design B - Balanced",
        "wing_loading": 75,
        "aspect_ratio": 8,
        "taper_ratio": 0.4,
        "sweep_angle_deg": 5
    },
    {
        "name": "Design C - High Efficiency",
        "wing_loading": 55,
        "aspect_ratio": 11,
        "taper_ratio": 0.35,
        "sweep_angle_deg": 2
    }
]

# Default aerodynamic assumptions when the user doesn't override them
DEFAULT_AIR_DENSITY = 1.225
DEFAULT_CL = 0.5
DEFAULT_CL_MAX = 1.5
DEFAULT_CD = 0.035


def _build_single_design(template, mtow, velocity, thrust,
                          air_density, cl, cl_max, cd0):
    """
    Given one design template and the user's target requirements,
    compute wing area/span from wing loading + aspect ratio, then
    run the full performance + geometry pipeline (same functions
    used by /calculate/design-aircraft), using an induced-drag-aware
    total CD so the comparison is aerodynamically meaningful.
    """

    wing_loading_value = template["wing_loading"]
    aspect_ratio_value = template["aspect_ratio"]

    # wing_loading = mtow / wing_area  ->  wing_area = mtow / wing_loading
    wing_area = mtow / wing_loading_value

    # aspect_ratio = wingspan^2 / wing_area  ->  wingspan = sqrt(AR * wing_area)
    wingspan = math.sqrt(aspect_ratio_value * wing_area)

    # Induced drag term - this is what actually differentiates the
    # designs' efficiency, since raw CL/CD alone does not.
    induced_cd = (cl ** 2) / (math.pi * OSWALD_EFFICIENCY * aspect_ratio_value)
    cd_total = cd0 + induced_cd

    lift_value = calculate_lift(air_density, velocity, wing_area, cl)
    drag_value = calculate_drag(air_density, velocity, wing_area, cd_total)

    performance = {
        "wing_loading": round(
            calculate_wing_loading(mtow, wing_area), 2
        ),
        "aspect_ratio": round(
            calculate_aspect_ratio(wingspan, wing_area), 2
        ),
        "lift": round(lift_value, 2),
        "drag": round(drag_value, 2),
        "stall_speed": round(
            calculate_stall_speed(mtow, air_density, wing_area, cl_max), 2
        ),
        "thrust_to_weight_ratio": round(
            calculate_thrust_to_weight_ratio(thrust, mtow), 2
        ),
        "rate_of_climb": round(
            calculate_rate_of_climb(thrust, drag_value, velocity, mtow), 2
        ),
        "effective_drag_coefficient": round(cd_total, 4)
    }

    geometry = {
        "wing": calculate_wing_geometry(
            wing_area,
            wingspan,
            template["taper_ratio"],
            template["sweep_angle_deg"]
        ),
        "fuselage": calculate_fuselage_geometry(wingspan),
        "tail": calculate_tail_geometry(wing_area, wingspan)
    }

    lift_to_drag = (
        lift_value / drag_value if drag_value > 0 else 0
    )

    return {
        "name": template["name"],
        "wing_loading_target": wing_loading_value,
        "aspect_ratio_target": aspect_ratio_value,
        "performance": performance,
        "geometry": geometry,
        "lift_to_drag_ratio": round(lift_to_drag, 2)
    }


def _score_design(design, priority):
    """
    Score a single design according to the chosen priority.
    Higher score = better for that priority.

    Note: thrust_to_weight_ratio is identical across all 3 designs
    here (thrust and mtow are fixed user inputs, unaffected by wing
    sizing), so it cannot be used to compare designs. For "speed",
    the design that can achieve the target velocity most efficiently
    (i.e. lowest drag at that speed) is the meaningful comparison -
    lower drag at a fixed thrust means more reserve thrust for
    acceleration and higher achievable top speed.
    """
    perf = design["performance"]

    if priority == "speed":
        return -perf["drag"]

    if priority == "climb":
        return perf["rate_of_climb"]

    # default / "efficiency" / "balanced"
    return design["lift_to_drag_ratio"]


def generate_recommendation(mtow, velocity, thrust, priority="efficiency",
                             air_density=DEFAULT_AIR_DENSITY,
                             cl=DEFAULT_CL, cl_max=DEFAULT_CL_MAX,
                             cd=DEFAULT_CD):
    """
    Main entry point. Returns all 3 candidate designs plus the
    recommended one for the given priority.
    """

    if mtow <= 0:
        raise ValueError("Target MTOW must be greater than zero.")

    if velocity <= 0:
        raise ValueError("Target cruise velocity must be greater than zero.")

    if thrust <= 0:
        raise ValueError("Thrust must be greater than zero.")

    valid_priorities = ["speed", "balanced", "climb", "efficiency"]
    if priority not in valid_priorities:
        raise ValueError(
            f"Priority must be one of: {', '.join(valid_priorities)}"
        )

    designs = [
        _build_single_design(
            template, mtow, velocity, thrust, air_density, cl, cl_max, cd
        )
        for template in DESIGN_TEMPLATES
    ]

    for design in designs:
        design["score"] = round(_score_design(design, priority), 3)

    best_design = max(designs, key=lambda d: d["score"])

    return {
        "designs": designs,
        "recommended_design": best_design["name"],
        "priority_used": priority
    }
