from pathlib import Path
import sqlite3 
import os

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clinic.db")

def init_db():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS patients ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "name TEXT NOT NULL, "
            "age INTEGER NOT NULL)"
        )


def add_patient(name, age):
    with sqlite3.connect(DB_FILE) as conn:
        cur = conn.execute(
            "INSERT INTO patients (name, age) VALUES (?, ?)", (name, age)
        )
        return cur.lastrowid

def get_all_patients():
    with sqlite3.connect(DB_FILE) as conn:
        return conn.execute(
            "SELECT id, name, age FROM patients ORDER BY id"
        ).fetchall()