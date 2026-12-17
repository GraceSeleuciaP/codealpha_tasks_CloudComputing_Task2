from flask import Flask, request, jsonify, render_template
from pathlib import Path
import sqlite3
import uuid

app = Flask(__name__)
DB_PATH = Path(__file__).with_name("bus_passes.db")

# Demo fares are illustrative and are always selected server-side.
ROUTES = {
    "Central - Campus": 25,
    "Central - Airport": 45,
    "Campus - Airport": 30
}
VALID_STATUSES = {"Pending", "Approved", "Rejected"}

def connect():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def initialize_db():
    with connect() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS passes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pass_id TEXT NOT NULL UNIQUE,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                route TEXT NOT NULL,
                fare INTEGER NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

@app.get("/")
def home():
    return render_template("index.html", routes=ROUTES)

@app.get("/api/routes")
def routes():
    return jsonify([{"route": name, "fare": fare} for name, fare in ROUTES.items()])

@app.get("/api/passes")
def list_passes():
    with connect() as con:
        rows = con.execute(
            "SELECT pass_id, name, email, route, fare, status, created_at "
            "FROM passes ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(row) for row in rows])

@app.post("/api/passes")
def create_pass():
    data = request.get_json(silent=True) or request.form
    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip().lower()
    route = str(data.get("route", "")).strip()

    if not name or not email or "@" not in email:
        return jsonify(error="Enter a name and valid email address."), 400
    if route not in ROUTES:
        return jsonify(error="Choose a valid route."), 400

    pass_id = "BUS-" + uuid.uuid4().hex[:10].upper()
    fare = ROUTES[route]  # Never trust a fare supplied by the browser.
    with connect() as con:
        con.execute(
            "INSERT INTO passes(pass_id, name, email, route, fare) VALUES (?, ?, ?, ?, ?)",
            (pass_id, name, email, route, fare)
        )
    return jsonify(
        message="Pass application submitted.",
        pass_id=pass_id,
        fare=fare,
        status="Pending"
    ), 201

@app.patch("/api/passes/<pass_id>/status")
def update_status(pass_id):
    data = request.get_json(silent=True) or {}
    status = str(data.get("status", "")).strip()
    if status not in VALID_STATUSES:
        return jsonify(error="Status must be Pending, Approved or Rejected."), 400
    with connect() as con:
        cur = con.execute("UPDATE passes SET status=? WHERE pass_id=?", (status, pass_id))
    if cur.rowcount == 0:
        return jsonify(error="Pass not found."), 404
    return jsonify(message="Pass status updated.", pass_id=pass_id, status=status)

if __name__ == "__main__":
    initialize_db()
    app.run(host="127.0.0.1", port=5002, debug=True)
