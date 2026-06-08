from . import ledger_bp
from flask import render_template
from flask_login import login_required
from models import Ledger

@ledger_bp.route("/ledger")
@login_required
def ledger_list():
    ledgers = Ledger.query.order_by(Ledger.created_at.desc()).all()
    return render_template("ledger/list.html", ledgers=ledgers)
