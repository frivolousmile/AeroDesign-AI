from flask import Flask, request, jsonify
from flask_cors import CORS
from models.aircraft import db

from routes.performance import performance_bp
from routes.aircraft import aircraft_bp
from routes.recommend import recommend_bp


# Create Flask application
app = Flask(__name__)
CORS(app, origins=["http://localhost:5173"])

# ---------------- DATABASE CONFIGURATION ----------------

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///aircraft.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


# ---------------- REGISTER BLUEPRINTS ----------------

app.register_blueprint(performance_bp)
app.register_blueprint(aircraft_bp)
app.register_blueprint(recommend_bp)


# ---------------- CREATE DATABASE ----------------

with app.app_context():
    db.create_all()


# ---------------- HOME ROUTE ----------------

@app.route("/")
def home():
    return {
        "project": "AeroDesign-AI",
        "status": "Running",
        "message": "Welcome to the AI-Powered Aircraft Design Dashboard!"
    }


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    app.run(debug=True)