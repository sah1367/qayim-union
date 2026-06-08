from . import member_bp
from flask import render_template, request, redirect, url_for, flash
from flask_login import login_required
from routes.decorators import admin_required
import jdatetime
from extensions import db
from models import Member


def jalali_to_gregorian(jdate_str):
    parts = jdate_str.split('-')
    jd = jdatetime.date(int(parts[0]), int(parts[1]), int(parts[2]))
    return jd.togregorian()


@member_bp.route("/members/add", methods=["GET", "POST"])
@admin_required
def add_member():
    if request.method == "POST":
        member = Member(
            name=request.form["name"],
            phone=request.form["phone"],
            join_date=jalali_to_gregorian(request.form["join_date"]),
            active=True if request.form.get("active") else False
        )
        db.session.add(member)
        db.session.commit()
        flash("عضو جدید ثبت شد", "success")
        return redirect(url_for("member.member_list"))

    today_j = jdatetime.date.today()
    return render_template("member/add.html", today_j=today_j)
