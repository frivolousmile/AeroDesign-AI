from flask import Blueprint, request, jsonify

from models.aircraft import db, Aircraft


# Create Blueprint
aircraft_bp = Blueprint(
    "aircraft",
    __name__
)


# ------------ SAVE AIRCRAFT API ------------

@aircraft_bp.route("/aircraft", methods=["POST"])
def save_aircraft():

    data = request.get_json()

    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    required_fields = [
        "name",
        "manufacturer",
        "mtow",
        "wing_area",
        "wingspan"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"'{field}' is required."
            }), 400

    try:
        aircraft = Aircraft(
            name=data["name"],
            manufacturer=data["manufacturer"],
            mtow=float(data["mtow"]),
            wing_area=float(data["wing_area"]),
            wingspan=float(data["wingspan"])
        )

        db.session.add(aircraft)
        db.session.commit()

    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400

    return jsonify({
        "message": "Aircraft saved successfully.",
        "aircraft": aircraft.to_dict()
    }), 201


# ------------ GET ALL AIRCRAFT API ------------

@aircraft_bp.route("/aircraft", methods=["GET"])
def get_aircraft():

    aircraft_list = Aircraft.query.all()

    return jsonify({
        "aircraft": [
            aircraft.to_dict()
            for aircraft in aircraft_list
        ]
    }), 200