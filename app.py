from flask import Flask
from config import Config
from extensions import db, login_manager
from routes.ledger import ledger_bp
from routes.public import public_bp
from routes.member import member_bp
from routes.auth import auth_bp
import jdatetime
from datetime import date, datetime

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
login_manager.init_app(app)

app.register_blueprint(ledger_bp)
app.register_blueprint(public_bp)
app.register_blueprint(member_bp)
app.register_blueprint(auth_bp)

# ─── Flask-Login: بارگذاری کاربر ─────────────────────────────────────────
@login_manager.user_loader
def load_user(user_id):
    from models import User
    return User.query.get(int(user_id))

# ─── Jinja2 filters برای تبدیل تاریخ به شمسی ────────────────────────────
@app.template_filter('jalali')
def to_jalali(value):
    if value is None:
        return '---'
    if isinstance(value, datetime):
        d = value.date()
    elif isinstance(value, date):
        d = value
    else:
        return str(value)
    jd = jdatetime.date.fromgregorian(date=d)
    return f"{jd.year}/{jd.month:02d}/{jd.day:02d}"

@app.template_filter('jalali_full')
def to_jalali_full(value):
    if value is None:
        return '---'
    if isinstance(value, datetime):
        jd = jdatetime.date.fromgregorian(date=value.date())
        return f"{jd.year}/{jd.month:02d}/{jd.day:02d}  |  {value.strftime('%H:%M')}"
    return to_jalali(value)

# ─── ساخت خودکار کاربر admin اگر وجود نداشت ─────────────────────────────
with app.app_context():
    db.create_all()
    from models import User
    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin', is_admin=True)
        admin.set_password('sayedali')
        db.session.add(admin)
        db.session.commit()
        print("✅ کاربر admin ساخته شد  |  رمز:sayedali")

if __name__ == "__main__":
    app.run(debug=True, port=5008)
