# DharamCare

A prototype of a digital accommodation and facility-management platform for Dharamshalas during large gatherings such as Kumbh Mela (Problem Statement PS 06).

**Live demo:**https://dharma-care.vercel.app/ 

> **Status: proposal-stage prototype.** Built in one day from our written proposal. It uses synthetic data, has no server and no login, and is not an approved or deployed service. See [docs/REAL_VS_SIMULATED.md](docs/REAL_VS_SIMULATED.md).

## What it shows

Three connected views over one shared state:

| View | What you can do |
|---|---|
| Pilgrim | Search Dharamshalas, see estimated free beds and last-updated time, request beds, report a problem, open the location on a map |
| Dharamshala manager | Check guests in and out on a bed grid, confirm pilgrim requests, mark cleaning and maintenance tasks done, resolve complaints |
| Event administrator | See beds, occupancy, open tasks and complaints across facilities, stale-data flags and recent activity |

Design principle: the software assists hospitality, it does not obstruct it. Availability is always shown as an estimate with a timestamp, never as a guarantee.

## Try it

Open the live link, or double-click `index.html` locally. Use "Reset demo data" at the bottom of the page to start over.

Suggested walkthrough (2 minutes):
1. Pilgrim tab: search "Trimbak" and notice the stale-data warning. Send a request for 2 beds at Panchavati Seva Dharamshala.
2. Manager tab: select the same Dharamshala and confirm the request, which holds the beds. Check a guest in and out.
3. Admin tab: see the counts and activity log update.

## Documentation

- [Problem statement and scope](docs/PROBLEM_STATEMENT.md)
- [Architecture: current prototype and proposed production design](docs/ARCHITECTURE.md)
- [What is real and what is simulated](docs/REAL_VS_SIMULATED.md)
- [Privacy and safety principles](docs/PRIVACY_AND_SAFETY.md)
- [Roadmap, pilot plan and KPIs](docs/ROADMAP.md)
- [API reference](docs/API.md)
- [Deployment and update guide](docs/DEPLOYMENT.md)

## Backend (separate, tested)

`backend/` holds a small FastAPI + SQLite service that enforces the bed-allocation rules (no double allocation, check-out only for active stays, audit log). It has 8 automated tests that run on every push through GitHub Actions. It is not yet connected to the frontend. See [backend/README.md](backend/README.md) and [docs/API.md](docs/API.md).

## Tech

Current prototype: one HTML file, vanilla JavaScript, browser localStorage. Proposed production stack: React + TypeScript, FastAPI, PostgreSQL, WebSockets, PWA.

## Team

Shital Jaykar and Ayush Korde, PVG's College of Engineering, Nashik.

## License

MIT, see [LICENSE](LICENSE).
