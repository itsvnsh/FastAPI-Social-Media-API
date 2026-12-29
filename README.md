# FastAPI Social Media API

A RESTful backend API built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, and **Alembic**, featuring JWT authentication, user management, CRUD operations for posts (with search, pagination, and vote counts), and upvoting/unvoting.

---

## Tech Stack

- **Framework:** FastAPI & Uvicorn
- **Database:** PostgreSQL (`psycopg2`)
- **ORM & Migrations:** SQLAlchemy & Alembic
- **Validation & Config:** Pydantic v2 & `pydantic-settings` (`.env`)
- **Authentication & Security:** JWT (`python-jose`), OAuth2 Bearer tokens, bcrypt hashing (`passlib`)

---

## Project Structure

```text
.
├── alembic/
│   ├── env.py
│   └── versions/          # Database migration scripts
├── app/
│   ├── routers/
│   │   ├── auth.py        # Login & JWT token endpoint
│   │   ├── post.py        # Post CRUD, search, pagination & vote counts
│   │   ├── user.py        # User registration & lookup
│   │   └── vote.py        # Vote / unvote endpoints
│   ├── config.py          # Environment configuration (BaseSettings)
│   ├── database.py        # SQLAlchemy engine & session dependency
│   ├── main.py            # FastAPI app, CORS & router registration
│   ├── models.py          # SQLAlchemy ORM models (Post, User, Votes)
│   ├── oauth2.py          # JWT creation & verification
│   ├── schemas.py         # Pydantic request/response schemas
│   └── utils.py           # Password hashing & verification helpers
├── alembic.ini
├── notes.md               # Study & reference notes
└── requirments.txt        # Python dependencies
```

---

## Setup & Installation

### 1. Create and activate a virtual environment
```bash
python3 -m venv fastapivenv
source fastapivenv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirments.txt
```

### 3. Configure environment variables
Create a `.env` file in the project root:
```env
DATABASE_HOSTNAME=localhost
DATABASE_PORT=5432
DATABASE_PASSWORD=your_postgres_password
DATABASE_NAME=fastapi
DATABASE_USERNAME=postgres
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

### 4. Run database migrations
Make sure your PostgreSQL database (`fastapi`) exists, then run:
```bash
alembic upgrade head
```

### 5. Start the development server
```bash
python -m uvicorn app.main:app --reload --reload-dir app
```

The API will be available at:
- **Base URL:** `http://127.0.0.1:8000`
- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

---

## API Endpoints

### Health
| Method | Endpoint | Auth | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | No | Welcome message |

### Authentication
| Method | Endpoint | Auth | Description |
| :--- | :--- | :--- | :--- |
| `POST` | `/login` | No | Log in with OAuth2 form data (`username` as email, `password`) and receive a Bearer JWT |

### Users
| Method | Endpoint | Auth | Description |
| :--- | :--- | :--- | :--- |
| `POST` | `/users/` | No | Register a new user |
| `GET` | `/users/{id}` | No | Fetch a user by ID |

### Posts
| Method | Endpoint | Auth | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/posts/` | Yes | List posts with vote counts (`limit`, `skip`, `search` query params) |
| `POST` | `/posts/` | Yes | Create a new post |
| `GET` | `/posts/{id}` | Yes | Get a single post by ID |
| `PUT` | `/posts/{id}` | Yes | Update a post by ID |
| `DELETE` | `/posts/{id}` | Yes | Delete a post by ID (owner only) |

### Votes
| Method | Endpoint | Auth | Description |
| :--- | :--- | :--- | :--- |
| `POST` | `/vote/` | Yes | Vote (`dir: 1`) or remove a vote (`dir: 0`) on a post (`post_id`) |
