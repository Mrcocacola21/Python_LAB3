import sqlite3
from database.db_init import DB_NAME

# ----------------- Cars -----------------
def fetch_all_cars():
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM cars")
        return cur.fetchall()

def add_car(car_data):
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO cars (model, year, plate, insurance_value, owner_name, owner_passport)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            car_data["model"],
            car_data["year"],
            car_data["plate"],
            car_data.get("insurance_value", 0),
            car_data.get("owner_name", ""),
            car_data.get("owner_passport", "")
        ))

def update_car(car_id, car_data):
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("""
            UPDATE cars
            SET model=?, year=?, plate=?, insurance_value=?, owner_name=?, owner_passport=?
            WHERE id=?
        """, (
            car_data["model"],
            car_data["year"],
            car_data["plate"],
            car_data.get("insurance_value", 0),
            car_data.get("owner_name", ""),
            car_data.get("owner_passport", ""),
            car_id
        ))

def delete_car(car_id):
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM cars WHERE id=?", (car_id,))

# ----------------- Violations -----------------
def fetch_all_violations():
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM violations")
        return cur.fetchall()

def add_violation(v_data):
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO violations (violation_type, fine) VALUES (?, ?)",
                    (v_data["violation_type"], v_data["fine"]))

def update_violation(v_id, v_data):
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("UPDATE violations SET violation_type=?, fine=? WHERE id=?",
                    (v_data["violation_type"], v_data["fine"], v_id))

def delete_violation(v_id):
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM violations WHERE id=?", (v_id,))

# ----------------- Facts -----------------
def fetch_all_facts():
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT f.id, f.violation_date, c.plate, f.owner_name, v.violation_type, f.fine
            FROM facts f
            JOIN cars c ON f.car_id = c.id
            JOIN violations v ON f.violation_id = v.id
        """)
        return cur.fetchall()

def add_fact(fact_data):
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO facts (car_id, violation_id, fine, owner_name, violation_date)
            VALUES (?, ?, ?, ?, ?)
        """, (
            fact_data["car_id"],
            fact_data["violation_id"],
            fact_data.get("fine", 0),
            fact_data.get("owner_name", ""),
            fact_data.get("violation_date", "")
        ))

def update_fact(fact_id, fact_data):
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("""
            UPDATE facts
            SET car_id=?, violation_id=?, fine=?, owner_name=?, violation_date=?
            WHERE id=?
        """, (
            fact_data["car_id"],
            fact_data["violation_id"],
            fact_data.get("fine", 0),
            fact_data.get("owner_name", ""),
            fact_data.get("violation_date", ""),
            fact_id
        ))

def delete_fact(fact_id):
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM facts WHERE id=?", (fact_id,))

def delete_facts_by_car_id(car_id):
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM facts WHERE car_id=?", (car_id,))


