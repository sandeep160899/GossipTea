# Gossip Tea POS

Petpooja-style point-of-sale web app for Gossip Tea built with FastAPI, SQLite, and React. Ships with Docker-ready backend, responsive POS UI with 80mm print layout, and seed data that models common tea shop items.

## Stack
- FastAPI + SQLAlchemy (sync) with SQLite by default (switchable via `DATABASE_URL`)
- React + Vite frontend, vanilla hooks for state
- Pytest & Vitest for backend/frontend tests
- Dockerfile for API, docker-compose helper for optional MySQL + Adminer
- Ruff/Black, ESLint/Prettier for linting

## Backend Quick Start (SQLite)
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp ../.env.example .env
python -m app.seed
uvicorn app.main:app --reload --port 8000
```
The API listens on `http://localhost:8000`. Adjust `DATABASE_URL` inside `.env` to point at another database (e.g., MySQL) when needed.

### Testing & Linting
```bash
cd backend
pytest
ruff check app
black --check app
```

## Frontend Quick Start
```bash
cd frontend
npm install
npm run dev  # http://localhost:5173
```
The frontend consumes `VITE_API` (defaults to `http://localhost:8000`). Configure in `.env` or via `VITE_API` when building.

### Frontend Testing & Linting
```bash
npm run test
npm run lint
npm run build
```

## Docker & Ops
1. Copy `.env.example` to `.env` at repo root and set `DATABASE_URL`.
2. From `ops/` run:
   ```bash
   docker compose up --build
   ```
3. API is exposed on `:8000`, Adminer on `:8080`.

### Optional MySQL
The compose file includes a commented `db` service. Uncomment it, run `docker compose up`, and set:
```
DATABASE_URL=mysql+pymysql://gossip:gossip@db:3306/gossip_tea
```
Run `python -m app.seed` once (with the new DB) to load base data.

### Backups
- SQLite: `bash ops/backup/dump_sqlite.sh`
- MySQL: `bash ops/backup/dump_mysql.sh <db> <user> <host> <outfile>`

## Printing
`PrintBill` renders an 80mm-friendly HTML block and calls `window.print()`. Customize the CSS in `frontend/src/styles/pos.css` for logo/branding or integrate ESC/POS later via `services/printing.py`.

## Deployment Notes
- Update `.env` with your production `DATABASE_URL` (e.g., Azure MySQL) and rebuild the API container.
- Frontend can be built with `npm run build` and deployed as static assets (Azure Static Web Apps, S3, etc.).
- Use `ops/docker-compose.yml` as a reference for orchestrating API + DB or translate it to Azure Container Apps.

## License
MIT © Gossip Tea
