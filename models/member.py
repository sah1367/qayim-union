from extensions import db
from datetime import date

class Member(db.Model):
    __tablename__ = "member"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20))
    join_date = db.Column(db.Date, default=date.today)
    active = db.Column(db.Boolean, default=True)
