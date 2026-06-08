from . import ledger_bp
from flask import render_template
from flask_login import login_required
from models import Ledger

@ledger_bp.route("/ledger/<int:id>")
@login_required
def ledger_detail(id):
    ledger = Ledger.query.get_or_404(id)
    return render_template("ledger/detail.html", ledger=ledger)
