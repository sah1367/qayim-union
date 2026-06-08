from . import ledger_bp
from flask import render_template, request
from flask_login import login_required
from models import Ledger
from extensions import db
from datetime import datetime

@ledger_bp.route("/ledger/expenses")
@login_required
def expense_list():
    month = request.args.get("month", "")
    query = Ledger.query.filter_by(type="withdraw")
    if month:
        query = query.filter(
            db.func.strftime('%Y-%m', Ledger.created_at) == month
        )
    expenses = query.order_by(Ledger.created_at.desc()).all()
    total = sum(e.amount for e in expenses)
    now = datetime.now()
    return render_template("ledger/expenses.html",
                           expenses=expenses, total=total,
                           month=month, now=now)


@ledger_bp.route("/ledger/external")
@login_required
def external_list():
    month = request.args.get("month", "")
    query = Ledger.query.filter_by(type="external_aid")
    if month:
        query = query.filter(
            db.func.strftime('%Y-%m', Ledger.created_at) == month
        )
    items = query.order_by(Ledger.created_at.desc()).all()
    total = sum(i.amount for i in items)
    now = datetime.now()
    return render_template("ledger/external.html",
                           items=items, total=total,
                           month=month, now=now)
