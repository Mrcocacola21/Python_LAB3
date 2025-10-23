import sqlite3

DB_NAME = "traffic.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")  # 🔥 УВІМКНЕННЯ КАСКАДІВ
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS cars (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        model TEXT NOT NULL,
        year INTEGER,
        plate TEXT UNIQUE NOT NULL,
        insurance_value REAL,
        owner_name TEXT,
        owner_passport TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS violations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        violation_type TEXT NOT NULL,
        fine REAL NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS facts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        car_id INTEGER NOT NULL,
        violation_id INTEGER NOT NULL,
        fine REAL NOT NULL,
        owner_name TEXT NOT NULL,
        violation_date TEXT,
        FOREIGN KEY(car_id) REFERENCES cars(id) ON DELETE CASCADE,
        FOREIGN KEY(violation_id) REFERENCES violations(id)
    )
    """)

    conn.commit()
    conn.close()
    print("База даних створена та готова до використання (з каскадним видаленням).")
