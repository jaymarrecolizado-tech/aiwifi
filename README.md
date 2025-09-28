# AI-Powered Dashboard for Free Wi-Fi Project

This repository contains a full-stack web application to sync Wi-Fi site data from Google Sheets to MySQL, expose FastAPI endpoints, and visualize data on a React + Leaflet frontend, with reporting and simple natural language query support.

## Stack
- Backend: FastAPI (Python), SQLAlchemy ORM, MySQL
- Frontend: React + Vite + Leaflet
- Reports: Pandas/OpenPyXL, ReportLab
- Sync: Google Sheets API via Service Account
- Deployment: Docker and Docker Compose

## Project Structure
```
backend/
  app/
    main.py
    database.py
    models.py
    schemas.py
    crud.py
    nl_query.py
    reports/report_utils.py
  sync/google_sheets_sync.py
  requirements.txt
  .env.example
  Dockerfile
  migrations/
    001_create_wifi_sites.sql
  migrate.py

frontend/
  index.html
  package.json
  tsconfig.json
  vite.config.ts
  src/
    main.tsx
    App.tsx
    api.ts
    types.ts
    styles.css
    components/MapView.tsx
    components/SitesTable.tsx
    components/QueryPanel.tsx
  Dockerfile

docker-compose.yml
```

## Environment Setup
1. Create `backend/.env` from `backend/.env.example` and set variables for DB and Google Sheets.
2. Ensure MySQL is running and accessible (XAMPP locally or via Docker Compose).

### Backend Environment Variables (`backend/.env`)
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=aiwifi

GOOGLE_SHEETS_CREDENTIALS_JSON=./service_account.json
GOOGLE_SHEET_ID=your_google_sheet_id
GOOGLE_SHEET_RANGE=Sheet1!A1:Z1000

ALLOWED_ORIGINS=http://localhost:5173
```

## Running Locally

### Using local tools
Backend:
- Install Python 3.11+
- `cd backend`
- `python -m venv .venv && .venv\\Scripts\\activate` (Windows)
- `pip install -r requirements.txt`
- Initialize DB: `python migrate.py` (applies SQL migration 001)
- Start server: `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`

Frontend:
- Install Node 18+
- `cd frontend`
- `npm install`
- `npm run dev` (dev server at http://localhost:5173)

### Using Docker Compose
- Ensure Docker is installed
- `docker compose up --build`

Services:
- MySQL: `localhost:3306` (user: root, password: rootpass, DB: aiwifi)
- Backend: http://localhost:8000
- Frontend: http://localhost:5173

## FastAPI Endpoints
- `POST /sync` — Fetches data from Google Sheets and upserts into MySQL.
- `GET /sites` — Returns Wi-Fi sites with optional filters: `status`, `province`.
- `GET /report?format=csv|excel|pdf` — Generates downloadable report for filtered data.
- `POST /query` — Natural language queries (e.g., "Show inactive sites in Cagayan").

## Notes
- Unknown Google Sheet columns are stored in `extra_data` JSON.
- `site_id` is unique and used for UPSERT.
- PDF report is a simple table with a summary count.