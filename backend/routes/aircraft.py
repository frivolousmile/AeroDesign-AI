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


# ------------ GET ONE AIRCRAFT API ------------

@aircraft_bp.route("/aircraft/<int:aircraft_id>", methods=["GET"])
def get_single_aircraft(aircraft_id):

    aircraft = Aircraft.query.get(aircraft_id)

    if aircraft is None:
        return jsonify({
            "error": "Aircraft not found."
        }), 404

    return jsonify({
        "aircraft": aircraft.to_dict()
    }), 200


# ------------ UPDATE AIRCRAFT API ------------

@aircraft_bp.route("/aircraft/<int:aircraft_id>", methods=["PUT"])
def update_aircraft(aircraft_id):

    aircraft = Aircraft.query.get(aircraft_id)

    if aircraft is None:
        return jsonify({
            "error": "Aircraft not found."
        }), 404

    data = request.get_json()

    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    try:
        if "name" in data:
            aircraft.name = data["name"]

        if "manufacturer" in data:
            aircraft.manufacturer = data["manufacturer"]

        if "mtow" in data:
            aircraft.mtow = float(data["mtow"])

        if "wing_area" in data:
            aircraft.wing_area = float(data["wing_area"])

        if "wingspan" in data:
            aircraft.wingspan = float(data["wingspan"])

        db.session.commit()

    except ValueError as e:
        db.session.rollback()

        return jsonify({
            "error": str(e)
        }), 400

    return jsonify({
        "message": "Aircraft updated successfully.",
        "aircraft": aircraft.to_dict()
    }), 200


# ------------ DELETE AIRCRAFT API ------------

@aircraft_bp.route("/aircraft/<int:aircraft_id>", methods=["DELETE"])
def delete_aircraft(aircraft_id):

    aircraft = Aircraft.query.get(aircraft_id)

    if aircraft is None:
        return jsonify({
            "error": "Aircraft not found."
        }), 404

    db.session.delete(aircraft)
    db.session.commit()

    return jsonify({
        "message": "Aircraft deleted successfully."
    }), 200