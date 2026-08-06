from flask import Flask, request, jsonify
from calculations.wing_loading import calculate_wing_loading
from calculations.aspect_ratio import calculate_aspect_ratio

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


# ---------------- RUN APPLICATION ----------------
if __name__ == "__main__":
    app.run(debug=True)