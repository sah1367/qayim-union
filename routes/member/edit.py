from . import member_bp
from flask import render_template, request, redirect, url_for, flash
from routes.decorators import admin_required
import jdatetime
from extensions import db
from models import Member


def jalali_to_gregorian(jdate_str):
    parts = jdate_str.split('-')
    jd = jdatetime.date(int(parts[0]), int(parts[1]), int(parts[2]))
    return jd.togregorian()


@member_bp.route("/members/edit/<int:id>", methods=["GET", "POST"])
@admin_required
def edit_member(id):
    member = Member.query.get_or_404(id)
    if request.method == "POST":
        member.name = request.form["name"]
        member.phone = request.form["phone"]
        member.join_date = jalali_to_gregorian(request.form["join_date"])
        member.active = True if request.form.get("active") else False
        db.session.commit()
        flash("اطلاعات عضو ویرایش شد", "success")
        return redirect(url_for("member.member_list"))

    member_j = jdatetime.date.fromgregorian(date=member.join_date)
    return render_template("member/edit.html", member=member, member_j=member_j)
