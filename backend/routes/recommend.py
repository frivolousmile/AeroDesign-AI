from flask import Blueprint, request, jsonify

from ai.recommend_engine import generate_recommendation

recommend_bp = Blueprint(
    "recommend",
    __name__,
    url_prefix="/recommend"
)


# ------------ COMPARE DESIGNS API ------------

@recommend_bp.route("/compare-designs", methods=["POST"])
def compare_designs():

    data = request.get_json()

    if data is None:
        return jsonify({
            "error": "No JSON data received."
        }), 400

    required_fields = ["target_mtow", "target_velocity", "thrust"]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"'{field}' is required."
            }), 400

    try:
        result = generate_recommendation(
            mtow=float(data["target_mtow"]),
            velocity=float(data["target_velocity"]),
            thrust=float(data["thrust"]),
            priority=data.get("priority", "efficiency"),
            air_density=float(data.get("air_density", 1.225)),
            cl=float(data.get("lift_coefficient", 0.5)),
            cl_max=float(data.get("cl_max", 1.5)),
            cd=float(data.get("drag_coefficient", 0.035))
        )

        return jsonify(result), 200

    except (ValueError, TypeError) as e:
        return jsonify({
            "error": str(e)
        }), 400
