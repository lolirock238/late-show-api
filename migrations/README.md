
# LateShow API

A Flask-based REST API for managing episodes, guests, and appearances on a late-night talk show.

## Features

- View all episodes and guests
- Get detailed information about specific episodes including their guest appearances
- Create new guest appearances with ratings
- Delete episodes (with cascade deletion of associated appearances)
- Full data validation on appearance ratings (1-5)

## Technologies Used

- **Flask** - Web framework
- **SQLAlchemy** - ORM for database management
- **Flask-Migrate** - Database migrations
- **SQLite** - Database
- **Flask-CORS** - Cross-origin resource sharing
- **SQLAlchemy-Serializer** - Model serialization

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd lateshow-firstname-lastname
```

2. Create and activate virtual environment:
```bash
pipenv install
pipenv shell
```

3. Install dependencies:
```bash
pip install flask flask-sqlalchemy flask-migrate flask-cors sqlalchemy-serializer
```

4. Initialize the database:
```bash
python init_db.py
```

5. Seed the database:
```bash
python seed.py
```

6. Run the application:
```bash
python app.py
```

The API will be available at `http://localhost:5555`

## Data Model

The application implements a many-to-many relationship between Episodes and Guests through Appearances:

- **Episode**: Represents a show episode with a date and episode number
- **Guest**: Represents a guest with a name and occupation  
- **Appearance**: Junction table linking Episodes and Guests with a rating (1-5)

### Relationships

- An Episode has many Guests through Appearance
- A Guest has many Episodes through Appearance
- An Appearance belongs to both an Episode and a Guest
- Cascade deletes are configured on Appearance relationships

## API Endpoints

### Episodes

#### `GET /episodes`
Returns a list of all episodes.

**Response Example:**
```json
[
  {
    "id": 1,
    "date": "1/11/99",
    "number": 1
  },
  {
    "id": 2,
    "date": "1/12/99",
    "number": 2
  }
]
```

#### `GET /episodes/:id`
Returns details of a specific episode including all appearances.

**Success Response (200):**
```json
{
  "id": 1,
  "date": "1/11/99",
  "number": 1,
  "appearances": [
    {
      "episode_id": 1,
      "guest": {
        "id": 1,
        "name": "Michael J. Fox",
        "occupation": "actor"
      },
      "guest_id": 1,
      "id": 1,
      "rating": 4
    }
  ]
}
```

**Error Response (404):**
```json
{
  "error": "Episode not found"
}
```

#### `DELETE /episodes/:id`
Deletes an episode and all associated appearances (cascade delete).

**Success Response:** `204 No Content`

**Error Response (404):**
```json
{
  "error": "Episode not found"
}
```

### Guests

#### `GET /guests`
Returns a list of all guests.

**Response Example:**
```json
[
  {
    "id": 1,
    "name": "Michael J. Fox",
    "occupation": "actor"
  },
  {
    "id": 2,
    "name": "Sandra Bernhard",
    "occupation": "Comedian"
  }
]
```

### Appearances

#### `POST /appearances`
Creates a new appearance linking a guest to an episode.

**Request Body:**
```json
{
  "rating": 5,
  "episode_id": 2,
  "guest_id": 3
}
```

**Success Response (201):**
```json
{
  "id": 6,
  "rating": 5,
  "guest_id": 3,
  "episode_id": 2,
  "episode": {
    "date": "1/12/99",
    "id": 2,
    "number": 2
  },
  "guest": {
    "id": 3,
    "name": "Tracey Ullman",
    "occupation": "television actress"
  }
}
```

**Validation Error Response (400):**
```json
{
  "errors": ["Rating must be between 1 and 5"]
}
```

## Validations

### Appearance Model
- **rating**: Required integer between 1 and 5 (inclusive)
- **episode_id**: Must reference an existing episode (foreign key constraint)
- **guest_id**: Must reference an existing guest (foreign key constraint)

Validation errors return a 400 status code with descriptive error messages.

## Testing

### Using Postman

1. Import the provided Postman collection: `challenge-4-lateshow.postman_collection.json`
2. Ensure the Flask server is running on port 5555
3. Run the requests in the collection to test all endpoints

### Using cURL
```bash
# Get all episodes
curl http://localhost:5555/episodes

# Get specific episode
curl http://localhost:5555/episodes/1

# Get all guests
curl http://localhost:5555/guests

# Create new appearance
curl -X POST http://localhost:5555/appearances \
  -H "Content-Type: application/json" \
  -d '{"rating": 5, "episode_id": 2, "guest_id": 3}'

# Delete episode
curl -X DELETE http://localhost:5555/episodes/1
```

## Project Structure
```
lateshow-firstname-lastname/
├── app.py                 # Main application with route definitions
├── config.py              # Flask app configuration and initialization
├── models.py              # SQLAlchemy models (Episode, Guest, Appearance)
├── seed.py                # Database seeding script
├── init_db.py             # Database initialization script
├── instance/
│   └── lateshow.db       # SQLite database file
├── migrations/            # Alembic migration files (if using flask db)
├── README.md              # This file
├── requirements.txt       # Python dependencies
└── Pipfile               # Pipenv configuration
```

## Database Schema
```
episodes                    guests
+----+----------+--------+  +----+------------------+--------------+
| id | date     | number |  | id | name             | occupation   |
+----+----------+--------+  +----+------------------+--------------+
| 1  | 1/11/99  | 1      |  | 1  | Michael J. Fox   | actor        |
| 2  | 1/12/99  | 2      |  | 2  | Sandra Bernhard  | Comedian     |
+----+----------+--------+  +----+------------------+--------------+
           |                           |
           |      appearances          |
           |  +----+--------+----------+------------+-------+
           +--| id | rating | episode_id | guest_id |
              +----+--------+------------+----------+-------+
              | 1  | 4      | 1          | 1        |
              | 2  | 5      | 2          | 3        |
              +----+--------+------------+----------+-------+
```

## Development Notes

- Serialization rules are configured to prevent infinite recursion when converting models to JSON
- Cascade deletes ensure referential integrity when episodes or guests are removed
- The API uses appropriate HTTP status codes (200, 201, 204, 400, 404)
- CORS is enabled for cross-origin requests

## Author

Nicole Kibe

## License

This project is part of a Phase 4 Code Challenge.
