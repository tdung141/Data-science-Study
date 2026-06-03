from app import create_app
from app.extensions import db
from app.services.seed_service import register_seed_command

app = create_app()

with app.app_context():
    db.create_all()
    print('Database tables created.')
