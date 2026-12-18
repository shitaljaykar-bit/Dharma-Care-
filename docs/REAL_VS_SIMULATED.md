# What is real and what is simulated

Please read this before judging the prototype.

| Works in the prototype | Simulated or not built |
|---|---|
| Search, bed request, problem report | All Dharamshalas, beds, tasks and numbers are synthetic |
| Check-in, check-out, hold and release of beds | No server or database: data lives in one browser |
| Request confirmation that holds beds | No login or roles: the role is picked with a tab |
| Task completion and complaint resolution | No real-time sync across devices (only tabs in the same browser) |
| Admin totals and stale-data flag | No offline queue, no PWA install, no conflict handling |
| Activity log | No printing or sharing of allocation slips, no SMS or notifications |
| Map link to OpenStreetMap search | Facility locations are not verified; the map link is a text search |

## Known limitations

- Two managers on different devices could allocate the same bed, because there is no shared backend.
- The stale-data threshold (30 minutes) is arbitrary and would need tuning with real facilities.
- No security, privacy or accessibility testing has been done.
- Nothing here has been tested with real Dharamshala staff or pilgrims.

## What would make it real

A shared backend with transactions, authentication and role-based access, an audit log, an offline queue, and a pilot with two or three willing facilities running in parallel with their paper register.
