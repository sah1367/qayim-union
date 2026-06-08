from flask import Blueprint, render_template
from flask_login import login_required
from sqlalchemy import func
from models import Ledger
from extensions import db
from datetime import datetime

public_bp = Blueprint("public", __name__)

@public_bp.route("/")
@login_required
def home():
    total_income = db.session.query(func.sum(Ledger.amount)).filter(
        Ledger.type == "deposit"
    ).scalar() or 0

    total_external = db.session.query(func.sum(Ledger.amount)).filter(
        Ledger.type == "external_aid"
    ).scalar() or 0

    total_expense = db.session.query(func.sum(Ledger.amount)).filter(
        Ledger.type == "withdraw"
    ).scalar() or 0

    balance = (total_income + total_external) - total_expense
    ledgers = Ledger.query.order_by(Ledger.created_at.desc()).all()
    now = datetime.now()

    return render_template(
        "public.html",
        total_income=total_income,
        total_external=total_external,
        total_expense=total_expense,
        balance=balance,
        ledgers=ledgers,
        now=now
    )
