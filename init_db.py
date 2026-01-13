
from config import app, db
from models import Episode, Guest, Appearance

with app.app_context():
    db.create_all()
    print("Database tables created successfully!")
    print(f"Tables created: {db.metadata.tables.keys()}")
