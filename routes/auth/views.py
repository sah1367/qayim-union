from . import auth_bp
from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from models import User


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    from flask_login import current_user
    if current_user.is_authenticated:
        return redirect(url_for('public.home'))

    if request.method == 'POST':
        action = request.form.get('action')

        # ورود به عنوان بازدیدکننده — بدون رمز
        if action == 'guest':
            guest = User.query.filter_by(username='guest').first()
            if not guest:
                from extensions import db
                guest = User(username='guest', is_admin=False)
                guest.set_password('__guest__')
                db.session.add(guest)
                db.session.commit()
            login_user(guest, remember=False)
            return redirect(url_for('public.home'))

        # ورود با نام کاربری و رمز (admin)
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        user = User.query.filter_by(username=username).first()

        if user and user.username != 'guest' and user.check_password(password):
            login_user(user, remember=True)
            return redirect(url_for('public.home'))
        else:
            flash('نام کاربری یا رمز عبور اشتباه است', 'error')

    return render_template('auth/login.html')


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))
