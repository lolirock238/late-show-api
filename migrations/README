# LateShow API

A Flask-based REST API for managing episodes, guests, and appearances on a late-night talk show.

## Features

- View all episodes and guests
- Get detailed information about specific episodes including their guest appearances
- Create new guest appearances with ratings
- Delete episodes (with cascade deletion of associated appearances)
- Full data validation on appearance ratings

## Technologies Used

- **Flask** - Web framework
- **SQLAlchemy** - ORM for database management
- **Flask-Migrate** - Database migrations
- **SQLite** - Database
- **Flask-CORS** - Cross-origin resource sharing

## Data Model

The application has three main models:

- **Episode**: Represents a show episode with a date and episode number
- **Guest**: Represents a guest with a name and occupation
- **Appearance**: Junction table linking Episodes and Guests with a rating (1-5)

### Relationships

- An Episode has many Guests through Appearance
- A Guest has many Episodes through Appearance
- An Appearance belongs to both an Episode and a Guest

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd late-show
```

2. Create a virtual environment:
```bash
python pipenv install
python pipenv shell-t0 activate the virtual environment.
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize the database:
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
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

## API Endpoints

### Episodes

#### GET /episodes
Returns a list of all episodes.

**Response:**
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

#### GET /episodes/:id
Returns details of a specific episode including all appearances.

**Response (Success):**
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

**Response (Not Found):**
```json
{
  "error": "Episode not found"
}
```
Status Code: 404

#### DELETE /episodes/:id
Deletes an episode and all associated appearances.

**Response (Success):**
Empty response with status code 204

**Response (Not Found):**
```json
{
  "error": "Episode not found"
}
```
Status Code: 404

### Guests

#### GET /guests
Returns a list of all guests.

**Response:**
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

#### POST /appearances
Creates a new appearance linking a guest to an episode.

**Request Body:**
```json
{
  "rating": 5,
  "episode_id": 2,
  "guest_id": 3
}
```

**Response (Success):**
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
Status Code: 201

**Response (Validation Error):**
```json
{
  "errors": ["Rating must be between 1 and 5"]
}
```
Status Code: 400

## Validations

### Appearance Model
- **rating**: Must be an integer between 1 and 5 (inclusive)
- **episode_id**: Must reference an existing episode
- **guest_id**: Must reference an existing guest

## Testing with Postman

Import the provided Postman collection (`challenge-4-lateshow.postman_collection.json`) to test all endpoints:

1. Open Postman
2. Click "Import"
3. Select "Upload Files"
4. Choose the collection file
5. Run requests against `http://localhost:5555`

## Project Structure

```
lateshow-firstname-lastname/
├── app.py                 # Main application and routes
├── config.py              # Configuration and app initialization
├── models.py              # Database models
├── seed.py                # Database seeding script
├── migrations/            # Database migration files
├── instance/              # SQLite database file
├── README.md              # This file
└── requirements.txt       # Python dependencies
```

## License

This project is part of a coding challenge and is for educational purposes.
Single-database configuration for Flask.



