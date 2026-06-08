# -*- coding: utf-8 -*-
"""
ساخت کاربر جدید
اجرا: python create_user.py
"""
from app import app
from extensions import db
from models import User

with app.app_context():

    print("\n=== sakht karbar jadid ===")
    username = input("username: ").strip()

    existing = User.query.filter_by(username=username).first()
    if existing:
        print("ERROR: in username ghablan vojood darad!")
    else:
        password = input("password: ").strip()
        role = input("naghsh: 1=modeer  2=faqat moshahedeh [1 ya 2]: ").strip()
        is_admin = (role == "1")

        user = User(username=username, is_admin=is_admin)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        print(f"OK: karbar '{username}' sakhte shod. admin={is_admin}")

    print("\n--- kaarbaran mojood ---")
    for u in User.query.all():
        role_label = "modeer" if u.is_admin else "moshahedeh"
        print(f"  {u.id}. {u.username} -- {role_label}")
    print("========================\n")
