from flask import request, jsonify
from config import app, db
from models import Episode, Guest, Appearance

@app.route('/')
def index():
    return '<h1>LateShow API</h1>'

# GET /episodes - Get all episodes
@app.route('/episodes', methods=['GET'])
def get_episodes():
    episodes = Episode.query.all()
    episodes_list = [episode.to_dict(only=('id', 'date', 'number')) for episode in episodes]
    return jsonify(episodes_list), 200

# GET /episodes/<int:id> - Get specific episode with appearances
@app.route('/episodes/<int:id>', methods=['GET'])
def get_episode(id):
    episode = Episode.query.filter(Episode.id == id).first()
    
    if not episode:
        return jsonify({"error": "Episode not found"}), 404
    
    # Include appearances with nested guest information
    episode_dict = episode.to_dict(only=('id', 'date', 'number', 'appearances'))
    
    # Format appearances to include guest details
    if episode_dict.get('appearances'):
        for appearance in episode_dict['appearances']:
            # Include all appearance fields and nested guest
            appearance_data = Appearance.query.get(appearance['id'])
            appearance['guest'] = appearance_data.guest.to_dict(only=('id', 'name', 'occupation'))
    
    return jsonify(episode_dict), 200

# DELETE /episodes/<int:id> - Delete an episode
@app.route('/episodes/<int:id>', methods=['DELETE'])
def delete_episode(id):
    episode = Episode.query.filter(Episode.id == id).first()
    
    if not episode:
        return jsonify({"error": "Episode not found"}), 404
    
    db.session.delete(episode)
    db.session.commit()
    
    return jsonify({}), 204

# GET /guests - Get all guests
@app.route('/guests', methods=['GET'])
def get_guests():
    guests = Guest.query.all()
    guests_list = [guest.to_dict(only=('id', 'name', 'occupation')) for guest in guests]
    return jsonify(guests_list), 200

# POST /appearances - Create a new appearance
@app.route('/appearances', methods=['POST'])
def create_appearance():
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data:
            return jsonify({"errors": ["No data provided"]}), 400
        
        rating = data.get('rating')
        episode_id = data.get('episode_id')
        guest_id = data.get('guest_id')
        
        # Check if episode and guest exist
        episode = Episode.query.get(episode_id)
        guest = Guest.query.get(guest_id)
        
        if not episode:
            return jsonify({"errors": ["Episode not found"]}), 404
        
        if not guest:
            return jsonify({"errors": ["Guest not found"]}), 404
        
        # Create new appearance (validation happens in model)
        new_appearance = Appearance(
            rating=rating,
            episode_id=episode_id,
            guest_id=guest_id
        )
        
        db.session.add(new_appearance)
        db.session.commit()
        
        # Return the created appearance with nested episode and guest
        response = new_appearance.to_dict(only=(
            'id', 'rating', 'guest_id', 'episode_id', 'episode', 'guest'
        ))
        
        return jsonify(response), 201
        
    except ValueError as e:
        # Validation error from model
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 400

if __name__ == '__main__':
    app.run(port=5555, debug=True)