# Black Market Boss — React + Django

The shop-operations application rebuilt with a React 19 frontend and Django 5.2 + Django REST Framework backend.

## Windows quick start

1. Install Python 3.12+ and Node.js 20+.
2. Double-click `SETUP.cmd` once.
3. Double-click `START-APP.cmd` whenever you want to run the application.

React opens at <http://127.0.0.1:5173>. Django runs at <http://127.0.0.1:8001> and React proxies `/api` requests to it.

## Architecture

```text
React components (Vite, port 5173)
            │ REST/JSON
            ▼
Django REST Framework (port 8001)
            │ transactions + row locks
            ▼
SQLite database (backend/shop.sqlite3)
```

The backend contains inventory, customer, transaction, and audit-log models. Checkout uses `transaction.atomic()` with `select_for_update()` so concurrent purchases cannot oversell stock. A failed validation rolls back the complete operation.

## Main workflows

- Shop Floor: request the next customer and receive relevant in-stock products.
- Transaction: accept an offer, use list price, or make a premium counteroffer.
- Inventory: create and edit products, pricing, location, quantity, and reorder threshold.
- Customers: inspect loyalty, visits, lifetime spending, and notes.
- Office: inspect daily metrics, receipts, and persistent audit events.

## Commands

Backend:

```powershell
cd backend
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe manage.py seed_demo
.venv\Scripts\python.exe manage.py test
.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001
```

Frontend:

```powershell
cd frontend
npm test
npm run build
npm run dev
```

The demo seeder is repeatable and does not duplicate records. Delete `backend/shop.sqlite3`, then rerun migrations and seeding only when you intentionally want a clean database.
