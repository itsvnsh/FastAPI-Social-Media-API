# FastAPI Project Notes

This file collects all notes and commented-out reference snippets from the codebase, along with their original file names, line numbers, and extra context.

---

## 1. Virtual Environment & Package Setup

### `app/main.py`
- **Line 1:** `### every time you create a virstual env do`
- **Line 2:** `# Step 1 python3 -m venv name of the virtual env`
- **Line 4:** `# Step 2 press cmd+shift+p choose python:select interpreter paste ./name of the virtual env/bin/python`
- **Line 6:** `# Step 3 activate it by doing source name of the virtual env/bin/activate`

**Extra Info:**
- Activate in terminal from the project root:
  ```bash
  source fastapivenv/bin/activate
  ```
- Install packages while the venv is active (`pip install fastapi uvicorn sqlalchemy psycopg2 passlib[bcrypt] pydantic[email]`).
- Verify which Python is active with `which python` or `python -m uvicorn ...` so conda/global Python isn't used by mistake.

### `app/__init__.py`
- **Line 1:** `## it will  turn it into proper python package in every folder i need this it can be empty no need to put anything inside it`

**Extra Info:**
- Every folder that you import as a Python package (`app/`, `app/routers/`) should contain an `__init__.py` file (it can be completely empty).

---

## 2. Running the Server & API Docs

### `app/routers/post.py`
- **Line 15:** `# Step 4 to launch the api we can use uvicorn app.main:app --reload`
- **Line 24:** `# http://127.0.0.1:8000/posts`
- **Line 26:** `#### We use postman to construct our own http requests`

**Extra Info:**
- Run from the project root (`/Users/vnsh/FASTAPI NOTES`):
  ```bash
  python -m uvicorn app.main:app --reload --reload-dir app
  ```
- `--reload-dir app` avoids unnecessary reloads when files inside `fastapivenv/` change.
- FastAPI automatically generates interactive docs at:
  - Swagger UI: `http://127.0.0.1:8000/docs`
  - ReDoc: `http://127.0.0.1:8000/redoc`

---

## 3. CRUD Operations & HTTP Methods

### `app/routers/post.py`
- **Line 48:** `# title str , content str , category , Bool published`
- **Line 50:** `# The Four CRUD Operations`
- **Line 51:** `# Create: Adds new data to a system. Example: Signing up for a new user account or adding an item to a shopping cart`
- **Line 52:** `# Read: Retrieves or views existing data without changing it. Example: Checking your profile page or searching for a product.`
- **Line 53:** `# Update: Modifies data that already exists. Example: Changing your password or editing your shipping address.`
- **Line 54:** `# Delete: Removes data permanently or flags it as removed. Example: Deleting a user account or clearing an item from a list.`
- **Line 56:** `# Create -> /posts`
- **Line 57:** `# Read -> /posts/:id`
- **Line 58:** `# # -> /posts`
- **Line 59:** `# Update -> /posts/:id`
- **Line 60:** `# DELETE -> /posts/:id`

**Extra Info:**
- Standard REST mapping in FastAPI:
  - `POST /posts` → `201 Created`
  - `GET /posts` → `200 OK` (list)
  - `GET /posts/{id}` → `200 OK` or `404 Not Found`
  - `PUT /posts/{id}` → `200 OK` or `404 Not Found`
  - `DELETE /posts/{id}` → `204 No Content` (returns no JSON body)

---

## 4. Path Parameters, Request Body & Pydantic Schemas

### `app/routers/post.py`
- **Line 30:** `### this will extract content from body and make a dict and put it in a payLoad variable`
- **Line 41:** `### **post.dict() unpack everything`
- **Line 64:** `## here we convert it to int  now if i enter any string the error will pop up`
- **Line 65:** `### have to change the type from str to int`
- **Line 71–72 (commented out):**
  ```python
  # response.status_code=status.HTTP_404_NOT_FOUND
  # return {'message':f'post with {id} not found'}
  ```

### `app/schemas.py`
- **Line 12:** `## can reduce or increase the feild that what i want to show to the user`

**Extra Info:**
- Type hints on path parameters (`id: int`) make FastAPI validate and convert the URL parameter automatically (returning `422 Unprocessable Entity` for non-integers).
- In Pydantic v2, `model_dump()` replaces deprecated `dict()`, and `from_attributes = True` replaces `orm_mode = True` so Pydantic can serialize SQLAlchemy model instances.
- Use separate request schemas (`Postcreate`, `UserCreate`) and response schemas (`Post`, `UserOut`) so sensitive fields like `password` are never returned.

---

## 5. Raw SQL (`psycopg2`) vs SQLAlchemy ORM Reference

### `app/routers/post.py`
- **Lines 18–21 (`get_post` — raw SQL):**
  ```python
  # cur.execute('''
  #     SELECT * from posts
  #     ''')
  # posts=cur.fetchall()
  ```
- **Lines 31–39 (`createpost` — raw SQL):**
  ```python
  # try:
  #     cur.execute('''
  #     insert into posts (title,content,published,rating) values (%s,%s,%s,%s) returning *
  #     ''',(post.title,post.content,post.published,post.rating))
  #     new_post=cur.fetchone()
  #     conn.commit()
  # except Exception:
  #     conn.rollback()
  #     raise
  ```
- **Lines 77–81 (`deletepost` — in-memory list & raw SQL):**
  ```python
  # find the index in the array that as required id
  # my_post.pop(index)
  # cur.execute(' delete from posts where id =%s returning *',(id,))
  # delete_post=cur.fetchone()
  # conn.commit()
  ```
- **Lines 94–96 (`update_post` — raw SQL):**
  ```python
  # cur.execute('update posts set title = %s, content=%s where id =%s returning * ',(post.title,post.content,id))
  # updated_post=cur.fetchone()
  # conn.commit()
  ```

**Extra Info:**
- Always use parameterized queries (`%s` with a tuple) in `psycopg2` to prevent SQL injection.
- With SQLAlchemy ORM:
  - Always call `db.commit()` after `add()`, `delete()`, or `update()`.
  - Call `db.refresh(obj)` after `db.commit()` on `INSERT` so database-generated columns (`id`, `created_at`) are populated on the returned object.
  - Note: `Base.metadata.create_all(bind=engine)` creates missing tables at startup, but does **not** alter existing tables—drop and recreate (or use Alembic migrations) when changing columns.
  - For SQLAlchemy 2.x with `psycopg2`, use the `postgresql+psycopg2://` driver prefix in `SQLALCHEMY_DATABASE_URL`.

---

## 6. Password Hashing

### `app/routers/user.py`
- **Line 15:** `##hash the password`

**Extra Info:**
- Never store plain-text passwords in the database. Hash them with `passlib` (`CryptContext(schemes=["bcrypt"], deprecated="auto")`) via `utils.hash(user.password)` before saving.


---

## 7. Signatures & How User Login Works (JWT Authentication)

### What is a Signature?
- **JWT Signature (Auth):** The third part of a JSON Web Token (`header.payload.signature`). It is created by taking the encoded `header` + `payload` and signing them with a secret key (using an algorithm like `HS256`):
  ```
  HMACSHA256(base64UrlEncode(header) + "." + base64UrlEncode(payload), SECRET_KEY)
  ```
  - **Why it matters:** The signature does **not** encrypt the payload (anyone can decode base64 and read `user_id` or `exp`), **it proves the token wasn't tampered with**. If a user changes `user_id` in the payload without knowing `SECRET_KEY`, the signature won't match and the server rejects the request (`401 Unauthorized`).
- **Function Signature (Python/FastAPI):** A function's name, parameters, type annotations, and return type (e.g., `def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db))`). FastAPI reads the signature to automatically validate inputs, inject dependencies (`Depends`), and generate `/docs`.

### How Logging In as a User Works (Step-by-Step)
1. **User submits credentials:** The client sends `POST /login` with `username` (email) and `password` (typically via `OAuth2PasswordRequestForm` as form-data, or a Pydantic login schema).
2. **Lookup user in DB:** The server queries the `users` table for a matching email (`db.query(models.User).filter(models.User.email == credentials.username).first()`). If not found, return `403 Forbidden` or `401 Unauthorized`.
3. **Verify password hash:** The server compares the plain-text password against the stored bcrypt hash using `pwd_context.verify(plain_password, hashed_password)`. If it fails, return `403`/`401` (never say specifically whether the email or password was wrong).
4. **Create & sign JWT:** If valid, the server creates a payload (e.g., `{"user_id": user.id, "exp": expiration_time}`) and signs it with `SECRET_KEY` + `ALGORITHM` (`HS256`) to produce an `access_token`.
5. **Return token to client:** The server returns `{"access_token": token, "token_type": "bearer"}`.
6. **Authenticated requests:** For protected routes (like `POST /posts`), the client sends the header:
   ```
   Authorization: Bearer <access_token>
   ```
7. **Server verifies signature:** A FastAPI dependency (`get_current_user`) decodes the token with `SECRET_KEY`, verifies the signature and expiration (`exp`), extracts `user_id`, and fetches/attaches the logged-in user before the route handler runs.
