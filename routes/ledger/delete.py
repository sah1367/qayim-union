from . import ledger_bp
from flask import redirect, url_for, flash
from routes.decorators import admin_required
from extensions import db
from models import Ledger


@ledger_bp.route("/ledger/delete/<int:id>")
@admin_required
def delete_ledger(id):
    ledger = Ledger.query.get_or_404(id)
    db.session.delete(ledger)
    db.session.commit()
    flash("تراکنش حذف شد", "success")
    return redirect(url_for("ledger.ledger_list"))
