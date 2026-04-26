# Frontend (React + Vite)

This folder contains the React frontend (Vite).

## Requirements

- Node.js 18+ recommended
- npm (or pnpm/yarn if you prefer, but commands below use npm)

## Setup & run (local)

From `frontend/`:

```bash
npm install
npm run dev
```

Vite dev server (default): `http://localhost:5173/`

## Build

```bash
npm run build
npm run preview
```

## Backend API URL

The frontend currently uses hardcoded URLs in:

- `src/utils/constants.js`

Defaults:

- `SERVER_URL`: `http://127.0.0.1:8000/`
- `API_BASE_URL`: `http://127.0.0.1:8000/api/v1/`
