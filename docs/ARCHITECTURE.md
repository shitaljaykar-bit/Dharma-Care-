# Architecture

## 1. Current prototype (what is in this repo)

A single `index.html` with vanilla JavaScript. All state lives in one object saved to the browser's localStorage under the key `dharamcare-demo-v1`. Another tab of the same browser stays in sync through the `storage` event.

State objects:

| Object | Fields (simplified) |
|---|---|
| Facility | id, name, area, beds[], last updated time |
| Bed | status (free, in use, held, repair), guest reference |
| Request | reference, facility, number of beds, status (new, confirmed) |
| Complaint | reference, facility, category, text, status (open, resolved) |
| Task | facility, description, done time |
| Activity log | time, description (latest 8) |

Bed status rules in the prototype:

- Free or held bed, check-in: becomes in use.
- In use bed, check-out: becomes free.
- Repair bed, tap: returns to free.
- Confirming a pilgrim request: holds the first free beds; if there are not enough free beds the manager is told to contact the pilgrim.

Availability on the pilgrim screen is labelled as an estimate and shows the last-updated time. A facility not updated for 30 minutes shows "Information may have changed".

## 2. Proposed production design (not built)

From the project dossier. Recommendations, not a finished system.

| Layer | Component | Responsibility |
|---|---|---|
| Client | React + TypeScript PWA | Pilgrim search, manager operations, admin dashboard, cached essential screens |
| API | Python FastAPI | Authentication, validation, business rules, REST endpoints |
| Real-time | WebSockets or server-sent events | Push occupancy and task changes to dashboards |
| Database | PostgreSQL | Facilities, units, beds, stay records, tasks, complaints, incidents, audit log |
| Background jobs | Scheduled worker | Stale-data flags, reminders, reports |
| Maps | OpenStreetMap or map links | Coordinates and navigation hand-off |

Key engineering rules for the production version:

- Availability is calculated from bed-level inventory, not typed in as free text.
- Allocation uses database transactions and a constraint so one bed can never have two active allocations.
- Every privileged change writes an audit event with the acting user.
- Offline actions are queued with a client-generated ID, then synchronised and validated on the server. An offline device cannot know another manager allocated the same bed, so a paper fallback and manual reconciliation are required.
