import os
import sqlite3
from datetime import datetime

DB_PATH = os.getenv("PARKING_DB_PATH", os.path.join("data", "parking.db"))

def connect():
    # sqlite creates the file but not its folder, so make sure it exists.
    os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vehicles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plate TEXT,
            entry_time TEXT,
            exit_time TEXT
        )
    """)
    conn.commit()
    conn.close()

def register_entry(plate):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM vehicles
        WHERE plate = ? AND exit_time IS NULL
    """, (plate,))

    active = cursor.fetchone()

    if active is None:
        cursor.execute("""
            INSERT INTO vehicles (plate, entry_time)
            VALUES (?, ?)
        """, (plate, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        conn.commit()
        conn.close()
        return "ENTRY"
    else:
        conn.close()
        return None

def register_exit(plate):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE vehicles
        SET exit_time = ?
        WHERE plate = ? AND exit_time IS NULL
    """, (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), plate))

    conn.commit()
    conn.close()
    return "EXIT"
