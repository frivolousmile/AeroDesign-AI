from flask import Blueprint, request, jsonify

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

# Create Blueprint
performance_bp = Blueprint(
    "performance",
    __name__,
    url_prefix="/calculate"
)


# ------------ WING LOADING API ------------

@performance_bp.route("/wing-loading", methods=["POST"])
def wing_loading():

    data = request.get_json()

    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    if "mtow" not in data or "wing_area" not in data:
        return jsonify({
            "error": "Both 'mtow' and 'wing_area' are required."
        }), 400

    mtow = data["mtow"]
    wing_area = data["wing_area"]

    try:
        result = calculate_wing_loading(mtow, wing_area)

    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400

    return jsonify({
        "wing_loading": round(result, 2),
        "unit": "kg/m²"
    })


# ------------ ASPECT RATIO API ------------

@performance_bp.route("/aspect-ratio", methods=["POST"])
def aspect_ratio():

    data = request.get_json()

    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    if "wingspan" not in data or "wing_area" not in data:
        return jsonify({
            "error": "Both 'wingspan' and 'wing_area' are required."
        }), 400

    wingspan = data["wingspan"]
    wing_area = data["wing_area"]

    try:
        result = calculate_aspect_ratio(wingspan, wing_area)

    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400

    return jsonify({
        "aspect_ratio": round(result, 2)
    })


# ------------ THRUST TO WEIGHT RATIO API ------------

@performance_bp.route("/thrust-to-weight", methods=["POST"])
def thrust_to_weight():

    data = request.get_json()

    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    if "thrust" not in data or "mass" not in data:
        return jsonify({
            "error": "Both 'thrust' and 'mass' are required."
        }), 400

    thrust = data["thrust"]
    mass = data["mass"]

    try:
        result = calculate_thrust_to_weight_ratio(thrust, mass)

    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400

    return jsonify({
        "thrust_to_weight_ratio": round(result, 2)
    })


# ------------ LIFT API ------------

@performance_bp.route("/lift", methods=["POST"])
def lift():

    data = request.get_json()

    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    required_fields = [
        "air_density",
        "velocity",
        "wing_area",
        "lift_coefficient"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"'{field}' is required."
            }), 400

    air_density = data["air_density"]
    velocity = data["velocity"]
    wing_area = data["wing_area"]
    lift_coefficient = data["lift_coefficient"]

    try:
        result = calculate_lift(
            air_density,
            velocity,
            wing_area,
            lift_coefficient
        )

    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400

    return jsonify({
        "lift": round(result, 2),
        "unit": "N"
    })


# ------------ STALL SPEED API ------------

@performance_bp.route("/stall-speed", methods=["POST"])
def stall_speed():

    data = request.get_json()

    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    required_fields = [
        "mass",
        "air_density",
        "wing_area",
        "cl_max"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"'{field}' is required."
            }), 400

    mass = data["mass"]
    air_density = data["air_density"]
    wing_area = data["wing_area"]
    cl_max = data["cl_max"]

    try:
        result = calculate_stall_speed(
            mass,
            air_density,
            wing_area,
            cl_max
        )

    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400

    return jsonify({
        "stall_speed": round(result, 2),
        "unit": "m/s"
    })


# ------------ RATE OF CLIMB API ------------

@performance_bp.route("/rate-of-climb", methods=["POST"])
def rate_of_climb():

    data = request.get_json()

    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    required_fields = [
        "thrust",
        "drag",
        "velocity",
        "mass"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"'{field}' is required."
            }), 400

    thrust = data["thrust"]
    drag = data["drag"]
    velocity = data["velocity"]
    mass = data["mass"]

    try:
        result = calculate_rate_of_climb(
            thrust,
            drag,
            velocity,
            mass
        )

    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400

    return jsonify({
        "rate_of_climb": round(result, 2),
        "unit": "m/s"
    })


# ------------ DRAG API ------------

@performance_bp.route("/drag", methods=["POST"])
def drag():

    data = request.get_json()

    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    required_fields = [
        "air_density",
        "velocity",
        "wing_area",
        "drag_coefficient"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"'{field}' is required."
            }), 400

    air_density = data["air_density"]
    velocity = data["velocity"]
    wing_area = data["wing_area"]
    drag_coefficient = data["drag_coefficient"]

    try:
        result = calculate_drag(
            air_density,
            velocity,
            wing_area,
            drag_coefficient
        )

    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400

    return jsonify({
        "drag": round(result, 2),
        "unit": "N"
    })

# ------------ COMPLETE AIRCRAFT PERFORMANCE API ------------

@performance_bp.route("/aircraft-performance", methods=["POST"])
def aircraft_performance():

    data = request.get_json()

    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    required_fields = [
        "mtow",
        "wing_area",
        "wingspan",
        "thrust",
        "mass",
        "air_density",
        "velocity",
        "lift_coefficient",
        "drag_coefficient",
        "cl_max"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"'{field}' is required."
            }), 400

    try:
        mtow = float(data["mtow"])
        wing_area = float(data["wing_area"])
        wingspan = float(data["wingspan"])
        thrust = float(data["thrust"])
        mass = float(data["mass"])
        air_density = float(data["air_density"])
        velocity = float(data["velocity"])
        lift_coefficient = float(data["lift_coefficient"])
        drag_coefficient = float(data["drag_coefficient"])
        cl_max = float(data["cl_max"])

        # Calculate wing loading
        wing_loading = calculate_wing_loading(
            mtow,
            wing_area
        )

        # Calculate aspect ratio
        aspect_ratio = calculate_aspect_ratio(
            wingspan,
            wing_area
        )

        # Calculate thrust-to-weight ratio
        thrust_to_weight = calculate_thrust_to_weight_ratio(
            thrust,
            mass
        )

        # Calculate lift
        lift = calculate_lift(
            air_density,
            velocity,
            wing_area,
            lift_coefficient
        )

        # Calculate drag
        drag = calculate_drag(
            air_density,
            velocity,
            wing_area,
            drag_coefficient
        )

        # Calculate stall speed
        stall_speed = calculate_stall_speed(
            mass,
            air_density,
            wing_area,
            cl_max
        )

        # Calculate rate of climb
        rate_of_climb = calculate_rate_of_climb(
            thrust,
            drag,
            velocity,
            mass
        )

    except (ValueError, TypeError) as e:
        return jsonify({
            "error": str(e)
        }), 400

    return jsonify({
        "performance": {
            "wing_loading": round(wing_loading, 2),
            "aspect_ratio": round(aspect_ratio, 2),
            "thrust_to_weight_ratio": round(thrust_to_weight, 2),
            "lift": round(lift, 2),
            "drag": round(drag, 2),
            "stall_speed": round(stall_speed, 2),
            "rate_of_climb": round(rate_of_climb, 2)
        },
        "units": {
            "wing_loading": "kg/m²",
            "aspect_ratio": "dimensionless",
            "thrust_to_weight_ratio": "dimensionless",
            "lift": "N",
            "drag": "N",
            "stall_speed": "m/s",
            "rate_of_climb": "m/s"
        }
    }), 200

# ------------ COMPLETE AIRCRAFT DESIGN API ------------


@performance_bp.route("/design-aircraft", methods=["POST"])
def design_aircraft():
    try:
        data = request.get_json()

        if data is None:
            return jsonify({
                "error": "No JSON data received."
            }), 400

        required_fields = [
            "mtow",
            "wing_area",
            "wingspan",
            "air_density",
            "velocity",
            "lift_coefficient",
            "cl_max",
            "drag_coefficient",
            "thrust"
        ]

        for field in required_fields:
            if field not in data:
                return jsonify({
                    "error": f"'{field}' is required."
                }), 400

        # --------------------------------
        # Get input values
        # --------------------------------

        mtow = data["mtow"]
        wing_area = data["wing_area"]
        wingspan = data["wingspan"]
        air_density = data["air_density"]
        velocity = data["velocity"]
        lift_coefficient = data["lift_coefficient"]
        cl_max = data["cl_max"]
        drag_coefficient = data["drag_coefficient"]
        thrust = data["thrust"]

        # Optional wing shape params (Phase 3)
        taper_ratio = data.get("taper_ratio", 0.4)
        sweep_angle_deg = data.get("sweep_angle_deg", 5.0)

        # --------------------------------
        # Performance calculations
        # --------------------------------

        wing_loading = calculate_wing_loading(
            mtow,
            wing_area
        )

        aspect_ratio = calculate_aspect_ratio(
            wingspan,
            wing_area
        )

        lift = calculate_lift(
            air_density,
            velocity,
            wing_area,
            lift_coefficient
        )

        drag = calculate_drag(
            air_density,
            velocity,
            wing_area,
            drag_coefficient
        )

        stall_speed = calculate_stall_speed(
            mtow,
            air_density,
            wing_area,
            cl_max
        )

        rate_of_climb = calculate_rate_of_climb(
            thrust,
            drag,
            velocity,
            mtow
        )

        thrust_to_weight = calculate_thrust_to_weight_ratio(
            thrust,
            mtow
        )

        # --------------------------------
        # Aircraft geometry calculations
        # --------------------------------

        wing_geometry = calculate_wing_geometry(
            wing_area,
            wingspan,
            taper_ratio,
            sweep_angle_deg
        )

        fuselage_geometry = calculate_fuselage_geometry(
            wingspan
        )

        tail_geometry = calculate_tail_geometry(
            wing_area,
            wingspan
        )

        # --------------------------------
        # Return complete aircraft design
        # --------------------------------

        return jsonify({
            "performance": {
                "wing_loading": round(wing_loading, 2),
                "aspect_ratio": round(aspect_ratio, 2),
                "lift": round(lift, 2),
                "drag": round(drag, 2),
                "stall_speed": round(stall_speed, 2),
                "rate_of_climb": round(rate_of_climb, 2),
                "thrust_to_weight_ratio": round(
                    thrust_to_weight,
                    2
                )
            },

            "geometry": {
                "wing": wing_geometry,
                "fuselage": fuselage_geometry,
                "tail": tail_geometry
            }
        }), 200

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 400