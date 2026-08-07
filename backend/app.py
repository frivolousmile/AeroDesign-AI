from flask import Flask, request, jsonify
from calculations.wing_loading import calculate_wing_loading
from calculations.aspect_ratio import calculate_aspect_ratio
from calculations.thrust_to_weight import calculate_thrust_to_weight_ratio
from calculations.lift import calculate_lift
from calculations.stall_speed import calculate_stall_speed
from calculations.rate_of_climb import calculate_rate_of_climb
from calculations.drag import calculate_drag 

# Create the Flask application
app = Flask(__name__)


# ---------------- HOME ROUTE ----------------
@app.route("/")
def home():
    return {
        "project": "AeroDesign-AI",
        "status": "Running",
        "message": "Welcome to the AI-Powered Aircraft Design Dashboard!"
    }


# ------------ WING LOADING API ------------
@app.route("/calculate/wing-loading", methods=["POST"])
def wing_loading():

    # Read JSON data sent by the client
    data = request.get_json()

    # Check whether JSON data is present
    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    # Check whether required fields exist
    if "mtow" not in data or "wing_area" not in data:
        return jsonify({
            "error": "Both 'mtow' and 'wing_area' are required."
        }), 400

    # Extract values from JSON
    mtow = data["mtow"]
    wing_area = data["wing_area"]

    # Calculate wing loading safely
    try:
        result = calculate_wing_loading(mtow, wing_area)

    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400

    # Return successful response
    return jsonify({
        "wing_loading": round(result, 2),
        "unit": "kg/m²"
    })


# ------------ ASPECT RATIO API ------------
@app.route("/calculate/aspect-ratio", methods=["POST"])
def aspect_ratio():

    # Read JSON data sent by the client
    data = request.get_json()

    # Check whether JSON data is present
    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    # Check whether required fields exist
    if "wingspan" not in data or "wing_area" not in data:
        return jsonify({
            "error": "Both 'wingspan' and 'wing_area' are required."
        }), 400

    # Extract values from JSON
    wingspan = data["wingspan"]
    wing_area = data["wing_area"]

    # Calculate aspect ratio safely
    try:
        result = calculate_aspect_ratio(wingspan, wing_area)

    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400

    # Return successful response
    return jsonify({
        "aspect_ratio": round(result, 2)
    })


# ------------ THRUST TO WEIGHT RATIO API ------------
@app.route("/calculate/thrust-to-weight", methods=["POST"])
def thrust_to_weight():

    # Read JSON data
    data = request.get_json()

    # Check whether JSON data is present
    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    # Check whether required fields exist
    if "thrust" not in data or "mass" not in data:
        return jsonify({
            "error": "Both 'thrust' and 'mass' are required."
        }), 400

    # Extract values
    thrust = data["thrust"]
    mass = data["mass"]

    # Calculate safely
    try:
        result = calculate_thrust_to_weight_ratio(thrust, mass)

    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400

    # Return response
    return jsonify({
        "thrust_to_weight_ratio": round(result, 2)
    })

# ------------ LIFT API ------------
@app.route("/calculate/lift", methods=["POST"])
def lift():

    # Read JSON data
    data = request.get_json()

    # Check whether JSON data is present
    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    # Check whether required fields exist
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

    # Extract values
    air_density = data["air_density"]
    velocity = data["velocity"]
    wing_area = data["wing_area"]
    lift_coefficient = data["lift_coefficient"]

    # Calculate safely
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

    # Return response
    return jsonify({
        "lift": round(result, 2),
        "unit": "N"
    })

# ------------ STALL SPEED API ------------
@app.route("/calculate/stall-speed", methods=["POST"])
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
@app.route("/calculate/rate-of-climb", methods=["POST"])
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
@app.route("/calculate/drag", methods=["POST"])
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

# ---------------- RUN APPLICATION ----------------
if __name__ == "__main__":
    app.run(debug=True)