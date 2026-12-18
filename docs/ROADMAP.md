# Roadmap, pilot plan and KPIs

## Phases (from the project dossier)

| Phase | Work | Output |
|---|---|---|
| 1. Discovery | Interview managers and volunteers; observe check-in and a cleaning round | Research notes and validated scope |
| 2. Design | Wireframes, data model, permission matrix, API spec | Design pack |
| 3. Core build | Authentication, facilities, bed inventory, check-in and check-out | Working manager app |
| 4. Public experience | Search, availability, directions, allocation reference | Pilgrim interface |
| 5. Operations | Tasks, complaints, admin dashboard | Oversight modules |
| 6. Reliability | Offline queue, audit log, backups, security tests | Pilot-ready build |
| 7. Pilot and review | Test with 2 or 3 willing facilities | Pilot report |

**Current position:** a one-day frontend prototype exists. Phase 1 (discovery) has not been done.

## Pilot idea

Start with 2 or 3 willing facilities in one area with written permission. Run in parallel with the paper register, using synthetic records for training first. Do not drop the paper process until digital counts reconcile with the physical register.

## KPIs to measure (set baselines first, no invented targets)

| KPI | Measurement |
|---|---|
| Occupancy accuracy | Digital free-bed count versus physical count at scheduled checks |
| Update freshness | Time from a physical change to its digital update |
| Check-in time | Median time in observed trials |
| Task completion | Share of tasks closed by their due time |
| Complaint resolution time | Creation to resolution, by priority |
| Offline recovery | Share of queued actions that sync correctly |

## Next three concrete steps

1. Interview 3 Dharamshala managers and write down their real check-in and availability process.
2. Revise the prototype to match what they say.
3. Only then decide whether a backend and pilot are worth building.
