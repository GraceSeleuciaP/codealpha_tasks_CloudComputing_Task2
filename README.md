# CodeAlpha Cloud Computing — Task 3: Cloud-Based Bus Pass System

A beginner-friendly web application for applying for and tracking bus passes.

## Features
- Apply for a pass using passenger name, email and route.
- Fare is calculated on the server using a fixed route fare table.
- Every successful application receives a unique pass ID.
- View applications and pass status.
- Admin-style status update endpoint for demo purposes.
- SQLite storage and input validation.

This is a local demonstration of a cloud-hostable application. It does not process payments or connect to a real transport authority. Deploying it to a cloud platform and configuring a production database are separate steps.

## Requirements
- Python 3.10+
- pip

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5002.

## Test
```bash
python -m unittest discover -s tests -v
```

## API
- `GET /api/routes` — list routes and fares.
- `POST /api/passes` — create a pass application.
- `GET /api/passes` — list applications.
- `PATCH /api/passes/<pass_id>/status` — update status for demonstration.

Example request:
```json
{"name":"Asha Kumar","email":"asha@example.com","route":"Central - Campus"}
```

## GitHub
Create a separate repository, e.g. `CodeAlpha_Cloud_Task3_Bus_Pass_System`, and upload this folder's contents.

## Before real-world use
Add authentication and role-based access, HTTPS, privacy controls, audit logs, secure production database configuration, and payment integration only if required. Do not store real passenger information in a public demo.
