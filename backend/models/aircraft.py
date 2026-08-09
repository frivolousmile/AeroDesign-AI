from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Aircraft(db.Model):
    __tablename__ = "aircraft"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    manufacturer = db.Column(db.String(100))

    mtow = db.Column(db.Float)

    wing_area = db.Column(db.Float)

    wingspan = db.Column(db.Float)

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "manufacturer": self.manufacturer,
            "mtow": self.mtow,
            "wing_area": self.wing_area,
            "wingspan": self.wingspan,
            "created_at": self.created_at
        }