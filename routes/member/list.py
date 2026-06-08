from . import member_bp
from flask import render_template
from flask_login import login_required
from models import Member

@member_bp.route("/members")
@login_required
def member_list():
    members = Member.query.all()
    return render_template("member/list.html", members=members)
