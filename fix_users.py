# -*- coding: utf-8 -*-
"""
python fix_users.py
"""
from app import app
from extensions import db
from models import User
from werkzeug.security import generate_password_hash

with app.app_context():

    print("\n=== check users in database ===")
    users = User.query.all()
    print(f"total users: {len(users)}")
    for u in users:
        print(f"  id={u.id}  username={u.username}  is_admin={u.is_admin}  hash={u.password_hash[:30]}...")

    print("\n=== reset / create users ===")

    # حذف و بازسازی admin
    admin = User.query.filter_by(username='admin').first()
    if admin:
        admin.password_hash = generate_password_hash('admin1234')
        admin.is_admin = True
        print("admin password reset to: admin1234")
    else:
        admin = User(username='admin', is_admin=True)
        admin.password_hash = generate_password_hash('admin1234')
        db.session.add(admin)
        print("admin created  password: admin1234")

    # حذف و بازسازی viewer1
    viewer = User.query.filter_by(username='viewer1').first()
    if viewer:
        viewer.password_hash = generate_password_hash('123456')
        viewer.is_admin = False
        print("viewer1 password reset to: 123456")
    else:
        viewer = User(username='viewer1', is_admin=False)
        viewer.password_hash = generate_password_hash('123456')
        db.session.add(viewer)
        print("viewer1 created  password: 123456")

    db.session.commit()

    print("\n=== final users ===")
    for u in User.query.all():
        role = "admin" if u.is_admin else "viewer"
        print(f"  {u.username}  [{role}]")

    print("\n=== test login ===")
    a = User.query.filter_by(username='admin').first()
    v = User.query.filter_by(username='viewer1').first()
    print(f"  admin   check_password('admin1234') = {a.check_password('admin1234')}")
    print(f"  viewer1 check_password('123456')    = {v.check_password('123456')}")
    print("===========================\n")
