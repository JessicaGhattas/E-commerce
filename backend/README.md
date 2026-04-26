# Backend (Django + DRF)

This folder contains the Django backend and REST API.

## Tech

- **Django**: 4.2.x
- **DRF**: `djangorestframework`
- **Auth**: JWT via `djangorestframework-simplejwt`
- **API docs**: Swagger/ReDoc via `drf-yasg`

## Requirements

- Python 3.10+ recommended
- (Optional) Postgres if you use `DATABASE_URL`

## Setup (local)

From `backend/`:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
```

Create `backend/.env` (this project expects it) and set at least:

- `SITE_URL`
- `STRIPE_PUBLIC_KEY`
- `STRIPE_SECRET_KEY`
- `PAYPAL_CLIENT_ID`
- `PAYPAL_SECRET_ID`

Then run:

```bash
python manage.py migrate
python manage.py runserver 8000
```

## Endpoints

- **Swagger UI**: `http://127.0.0.1:8000/`
- **ReDoc**: `http://127.0.0.1:8000/redoc/`
- **API base**: `http://127.0.0.1:8000/api/v1/`
- **Admin**: `http://127.0.0.1:8000/admin/`

## Database

- Default is **SQLite** (`db.sqlite3`).
- To use Postgres, set `DATABASE_URL` in `.env` (parsed via `dj-database-url`).

## Common commands

```bash
python manage.py createsuperuser
python manage.py makemigrations
python manage.py migrate
```
