from . import member_bp
from flask import render_template
from flask_login import login_required
from models import Member, Ledger

@member_bp.route("/member/<int:id>")
@login_required
def member_detail(id):
    member = Member.query.get_or_404(id)
    ledgers = Ledger.query.filter_by(member_id=id).order_by(Ledger.created_at.desc()).all()

    total_deposit  = sum(l.amount for l in ledgers if l.type == "deposit")
    total_withdraw = sum(l.amount for l in ledgers if l.type == "withdraw")
    balance = total_deposit - total_withdraw

    return render_template(
        "member/detail.html",
        member=member,
        ledgers=ledgers,
        total_deposit=total_deposit,
        total_withdraw=total_withdraw,
        balance=balance
    )
