from . import member_bp
from flask import redirect, url_for, flash
from routes.decorators import admin_required
from extensions import db
from models import Member


@member_bp.route("/members/delete/<int:id>")
@admin_required
def delete_member(id):
    member = Member.query.get_or_404(id)
    db.session.delete(member)
    db.session.commit()
    flash("عضو حذف شد", "success")
    return redirect(url_for("member.member_list"))
