from . import ledger_bp
from flask import render_template, request, redirect, url_for
from routes.decorators import admin_required
from datetime import datetime
import jdatetime
from extensions import db
from models import Ledger, Member


def jalali_to_gregorian(jdate_str):
    parts = jdate_str.split('-')
    jd = jdatetime.date(int(parts[0]), int(parts[1]), int(parts[2]))
    return jd.togregorian()


@ledger_bp.route("/ledger/add", methods=["GET", "POST"])
@admin_required
def add_ledger():
    members = Member.query.all()
    if request.method == "POST":
        date_str = request.form.get("created_at")
        if date_str:
            greg_date = jalali_to_gregorian(date_str)
            now = datetime.now()
            created_at = datetime(greg_date.year, greg_date.month, greg_date.day,
                                  now.hour, now.minute, now.second)
        else:
            created_at = datetime.now()

        ledger = Ledger(
            created_at=created_at,
            amount=float(request.form["amount"]),
            member_id=request.form.get("member_id") or None,
            description=request.form["description"],
            type=request.form.get("type")
        )
        db.session.add(ledger)
        db.session.commit()
        return redirect(url_for("ledger.ledger_list"))

    today_j = jdatetime.date.today()
    return render_template("ledger/add.html", members=members, today_j=today_j)
