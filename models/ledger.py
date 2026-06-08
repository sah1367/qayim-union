from datetime import datetime, timezone
from extensions import db

class Ledger(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey("member.id"))
    amount = db.Column(db.Float, nullable=False)
    description = db.Column(db.String(200))
    
    type = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    member = db.relationship("Member", backref="ledgers")
