from config import app, db
from models import Episode, Guest, Appearance
import csv

def seed_database():
    with app.app_context():
        # Clear existing data
        print("Clearing database...")
        Appearance.query.delete()
        Episode.query.delete()
        Guest.query.delete()
        db.session.commit()
        
        # Seed Episodes
        print("Seeding episodes...")
        episodes_data = [
            {"date": "1/11/99", "number": 1},
            {"date": "1/12/99", "number": 2},
            {"date": "1/13/99", "number": 3},
            {"date": "1/14/99", "number": 4},
            {"date": "1/15/99", "number": 5},
        ]
        
        episodes = []
        for ep_data in episodes_data:
            episode = Episode(**ep_data)
            episodes.append(episode)
            db.session.add(episode)
        
        # Seed Guests
        print("Seeding guests...")
        guests_data = [
            {"name": "Michael J. Fox", "occupation": "actor"},
            {"name": "Sandra Bernhard", "occupation": "Comedian"},
            {"name": "Tracey Ullman", "occupation": "television actress"},
            {"name": "Gillian Anderson", "occupation": "actor"},
            {"name": "Tom Cruise", "occupation": "actor"},
        ]
        
        guests = []
        for guest_data in guests_data:
            guest = Guest(**guest_data)
            guests.append(guest)
            db.session.add(guest)
        
        db.session.commit()
        
        # Seed Appearances
        print("Seeding appearances...")
        appearances_data = [
            {"rating": 4, "episode_id": 1, "guest_id": 1},
            {"rating": 5, "episode_id": 2, "guest_id": 3},
            {"rating": 3, "episode_id": 1, "guest_id": 2},
            {"rating": 5, "episode_id": 3, "guest_id": 4},
            {"rating": 4, "episode_id": 4, "guest_id": 5},
        ]
        
        for app_data in appearances_data:
            appearance = Appearance(**app_data)
            db.session.add(appearance)
        
        db.session.commit()
        print("Database seeded successfully!")

if __name__ == '__main__':
    seed_database()