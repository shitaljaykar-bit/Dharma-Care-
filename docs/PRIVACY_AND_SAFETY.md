# Privacy and safety principles

These are design principles for a future real deployment. The prototype uses synthetic data only.

## Data minimisation

- Do not require Aadhaar for search, request or check-in, and do not store Aadhaar numbers.
- Use a reference number or group code instead of a full identity record wherever possible.
- Never show guest names, phone numbers or documents on any public screen.
- Define a retention period and a deletion process with each participating institution.

## Access control

- Public users see only facility details and approximate availability.
- Managers see only their own facility.
- Event administrators see aggregate facility-level information.
- Every allocation, check-out, user change and complaint closure is recorded in an audit log.

## Legal check before real data

Before collecting real pilgrim information, review the Digital Personal Data Protection Act, 2023, its commencement notifications and the Rules, with the institution's legal adviser. Provisions came into force in phases, so confirm what applies at the time of deployment. This repository does not give legal advice.

## Safety

DharamCare is not an emergency service. A real deployment must show locally verified emergency contacts and tell users to call the appropriate emergency service or on-site authority. A complaint ticket must never delay an urgent call for help. Availability is an estimate and is never a guaranteed booking.
