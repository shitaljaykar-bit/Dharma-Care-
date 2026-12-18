# API (prototype backend)

Base URL when running locally: `http://127.0.0.1:8000`. Interactive docs at `/docs`. There is no authentication yet.

| Method and path | Purpose | Success | Errors |
|---|---|---|---|
| GET /facilities | List facilities with total, free and in-use beds and a stale flag | 200 | |
| GET /facilities/{id} | One facility | 200 | 404 |
| POST /facilities/{id}/stays | Check in. Body: `guest_ref`, optional `bed_id` (otherwise the first free bed) | 201 | 404 unknown facility or bed, 409 bed not free or no free bed |
| PATCH /stays/{id}/checkout | Check out and free the bed | 200 | 404 unknown stay, 409 already closed |
| GET /admin/overview | Totals across facilities and the list of stale facilities | 200 | |

Rules enforced: no double allocation of a bed, check-out only for an active stay, every check-in and check-out written to the audit log, facility "stale" if not updated for 30 minutes.

Not built yet: tasks, complaints, pilgrim requests, authentication and roles.
