# E-commerce (Django + React)

Full‑stack e‑commerce app:

- **Backend**: Django + DRF (JWT auth), Swagger docs via `drf-yasg`
- **Frontend**: React + Vite

## Project structure

- `backend/`: Django project + API (`/api/v1/`)
- `frontend/`: React app (Vite)

## Quick start (local development)

### 1) Backend (Django API)

From `backend/`:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8000
```

API docs:

- **Swagger UI**: `http://127.0.0.1:8000/`
- **ReDoc**: `http://127.0.0.1:8000/redoc/`
- **API base**: `http://127.0.0.1:8000/api/v1/`

### 2) Frontend (React)

From `frontend/`:

```bash
npm install
npm run dev
```

Frontend URL (default): `http://localhost:5173/`

## Configuration / environment variables

The backend reads environment variables from `backend/.env` (see `backend/backend/settings.py`).

At minimum, set:

- `SITE_URL` (example: `http://localhost:5173`)
- `STRIPE_PUBLIC_KEY`, `STRIPE_SECRET_KEY`
- `PAYPAL_CLIENT_ID`, `PAYPAL_SECRET_ID`

Optional (depending on features you use):

- `DATABASE_URL` (if you want Postgres instead of the default SQLite)
- Mail provider keys (Mailgun / Mailersend) used by `django-anymail`
- S3 storage keys (AWS) used by `django-storages`

## Notes

- **Frontend → Backend URL**: the frontend currently uses a hardcoded backend URL in `frontend/src/utils/constants.js` (defaults to `http://127.0.0.1:8000/`).
- **Do not commit secrets**: keep real Stripe/PayPal/AWS keys out of git and out of screenshots/logs.