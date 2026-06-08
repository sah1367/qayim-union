import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    # PostgreSQL از متغیر محیطی خوانده میشه (Render این رو خودش تنظیم میکنه)
    # برای تست محلی: export DATABASE_URL="postgresql://user:pass@localhost/dbname"
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///' + os.path.join(BASE_DIR, 'instance/fund.db'))
    
    # Render گاهی آدرس رو با postgres:// میده، باید postgresql:// بشه
    if SQLALCHEMY_DATABASE_URI and SQLALCHEMY_DATABASE_URI.startswith('postgres://'):
        SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI.replace('postgres://', 'postgresql://', 1)

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.environ.get('SECRET_KEY', 'fundapp-secret-key-2024')
