# TeamBoard

Django REST backend for the TeamBoard knowledge base API.

## Setup

Requires Python 3.11+ and Docker.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # Windows: copy .env.example .env
```

Edit `.env` and replace both `replace-me` values (`SECRET_KEY` and `DB_PASSWORD`).

### 1. Start the database

```bash
docker compose up -d --wait
```

To inspect it in PGAdmin, connect to `127.0.0.1:5432` with the `DB_NAME`, `DB_USER` and `DB_PASSWORD` values from `.env`.
The tables are `api_company`, `api_kbentry` and `api_querylog`.

### 2. Apply migrations

```bash
python manage.py migrate
```

### 3. Seed the knowledge base

```bash
python manage.py seed_kb
```

The command is safe to run more than once.

### 4. Run the server

```bash
python manage.py runserver
```

The API is served at `http://127.0.0.1:8000`.

## Endpoints

| Method | Path | Access |
| --- | --- | --- |
| POST | `/api/auth/register/` | Public |
| POST | `/api/auth/login/` | Public |
| POST | `/api/kb/query/` | JWT |
| GET | `/api/admin/usage-summary/` | JWT, company role `admin` |

Send the token as `Authorization: Bearer <access>`. Access tokens expire after 5 minutes; log in again for a new one.

## Create a platform admin

Register an account named `teamboard_admin` through `/api/auth/register/`, then change its role in PGAdmin:

```sql
UPDATE api_company SET role = 'admin'
WHERE user_id = (SELECT id FROM auth_user WHERE username = 'teamboard_admin');
```

## Postman

1. Import `postman/TeamBoard.postman_collection.json`.
2. Create the platform admin above and set the `adminUsername` and `adminPassword` collection variables.
3. Run the whole collection in order. Request 0 logs the admin in; requests 1 to 11 are the scenarios.

Scenario 11 checks the query logs through the API. To see the rows in PGAdmin:

```sql
SELECT * FROM api_querylog ORDER BY queried_at DESC LIMIT 2;
```
