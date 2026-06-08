from . import ledger_bp
from flask import render_template, request, redirect, url_for, flash
from routes.decorators import admin_required
from datetime import datetime
import jdatetime
from extensions import db
from models import Ledger, Member


def jalali_to_gregorian(jdate_str):
    parts = jdate_str.split('-')
    jd = jdatetime.date(int(parts[0]), int(parts[1]), int(parts[2]))
    return jd.togregorian()


@ledger_bp.route("/ledger/edit/<int:id>", methods=["GET", "POST"])
@admin_required
def edit_ledger(id):
    ledger = Ledger.query.get_or_404(id)
    members = Member.query.all()
    if request.method == "POST":
        date_str = request.form.get("created_at")
        greg_date = jalali_to_gregorian(date_str)
        orig = ledger.created_at
        ledger.created_at = datetime(greg_date.year, greg_date.month, greg_date.day,
                                     orig.hour, orig.minute, orig.second)
        ledger.amount = float(request.form["amount"])
        ledger.member_id = request.form["member_id"] or None
        ledger.description = request.form["description"]
        ledger.type = request.form.get("type")
        db.session.commit()
        flash("ویرایش شد", "success")
        return redirect(url_for("ledger.ledger_list"))

    ledger_j = jdatetime.date.fromgregorian(date=ledger.created_at.date())
    return render_template("ledger/edit.html", ledger=ledger, ledger_j=ledger_j, members=members)
