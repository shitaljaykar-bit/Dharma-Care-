# DharamCare backend (prototype)

A small FastAPI + SQLite service that implements the bed-allocation rules from the project dossier. It is **not yet connected** to the frontend in `index.html`, which still keeps its data in the browser.

## Run it (Python 3.10 or newer)

```
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive API documentation.

## Run the tests

```
cd backend
python -m pytest -q
```

## What the tests prove

- A bed cannot be allocated twice (rejected by the API with 409).
- The database itself also refuses a second active stay on the same bed (a unique partial index), so the rule holds even if the API code has a bug.
- A full facility rejects new check-ins; check-out frees the bed exactly once.
- Unknown ids return 404; check-in and check-out are written to an audit log.

## Limits

No authentication, no offline queue, no real-time push, synthetic seed data only. SQLite is used for simplicity; the production plan is PostgreSQL, where the same unique partial index works.
