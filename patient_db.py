import os
import sqlite3
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "clinic.db")
RECEIPTS_DIR = os.path.join(BASE_DIR, "receipts")


def init_db():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS patients ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "name TEXT NOT NULL, "
            "age INTEGER NOT NULL, "
            "diagnosis TEXT NOT NULL DEFAULT '', "
            "symptoms TEXT NOT NULL DEFAULT '', "
            "vitals TEXT NOT NULL DEFAULT '', "
            "prescription TEXT NOT NULL DEFAULT '', "
            "fee REAL NOT NULL DEFAULT 0.0, "
            "patient_username TEXT NOT NULL DEFAULT '', "
            "last_updated TEXT NOT NULL DEFAULT '')"
        )


        existing_cols = {
            row[1] for row in conn.execute("PRAGMA table_info(patients)").fetchall()
        }
        for column in ("diagnosis", "symptoms", "vitals", "prescription"):
            if column not in existing_cols:
                conn.execute(
                    f"ALTER TABLE patients ADD COLUMN {column} TEXT NOT NULL DEFAULT ''"
                )
        if "fee" not in existing_cols:
            conn.execute(
                "ALTER TABLE patients ADD COLUMN fee REAL NOT NULL DEFAULT 0.0"
            )
        if "patient_username" not in existing_cols:
            conn.execute(
                "ALTER TABLE patients ADD COLUMN patient_username TEXT NOT NULL DEFAULT ''"
            )
        if "last_updated" not in existing_cols:
            conn.execute(
                "ALTER TABLE patients ADD COLUMN last_updated TEXT NOT NULL DEFAULT ''"
            )
        if "medical_info" in existing_cols:
            conn.execute(
                "UPDATE patients SET diagnosis = medical_info "
                "WHERE diagnosis = '' AND symptoms = '' AND vitals = '' "
                "AND prescription = '' AND medical_info != ''"
            )
            if sqlite3.sqlite_version_info >= (3, 35, 0):
                conn.execute("ALTER TABLE patients DROP COLUMN medical_info")

        conn.execute(
            "CREATE TABLE IF NOT EXISTS users ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "username TEXT NOT NULL UNIQUE, "
            "password TEXT NOT NULL, "
            "role TEXT NOT NULL, "
            "first_name TEXT NOT NULL, "
            "middle_name TEXT NOT NULL, "
            "last_name TEXT NOT NULL, "
            "dob TEXT NOT NULL, "
            "address TEXT NOT NULL)"
        )
        conn.execute(
            "INSERT OR IGNORE INTO users "
            "(username, password, role, first_name, middle_name, last_name, dob, address) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            ("admin", "admin123", "Employee", "Clinic", "System", "Admin", "2000-01-01", "Main Clinic"),
        )



def create_user(username, password, first_name, middle_name, last_name, dob, address, role="Patient"):
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute(
            "INSERT INTO users "
            "(username, password, role, first_name, middle_name, last_name, dob, address) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (
                username,
                password,
                role,
                first_name.title(),
                middle_name.title(),
                last_name.title(),
                dob,
                address,
            ),
        )


def authenticate_user(username, password):
    with sqlite3.connect(DB_FILE) as conn:
        return conn.execute(
            "SELECT username, role FROM users WHERE username = ? AND password = ?",
            (username, password),
        ).fetchone()


def get_user_profile(username):
    with sqlite3.connect(DB_FILE) as conn:
        return conn.execute(
            "SELECT first_name, middle_name, last_name, dob, address, role "
            "FROM users WHERE username = ?",
            (username,),
        ).fetchone()


def get_all_users():
    with sqlite3.connect(DB_FILE) as conn:
        return conn.execute(
            "SELECT id, username, first_name, middle_name, last_name, dob, address, role "
            "FROM users ORDER BY id"
        ).fetchall()


def get_registered_patients():
    with sqlite3.connect(DB_FILE) as conn:
        return conn.execute(
            "SELECT username, first_name, middle_name, last_name, dob "
            "FROM users WHERE role = 'Patient' ORDER BY first_name"
        ).fetchall()


def update_user_role(username, new_role):
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute(
            "UPDATE users SET role = ? WHERE username = ?",
            (new_role, username),
        )


def get_dashboard_counts():
    with sqlite3.connect(DB_FILE) as conn:
        patient_users = conn.execute(
            "SELECT COUNT(*) FROM users WHERE role = 'Patient'"
        ).fetchone()[0]
        employees = conn.execute(
            "SELECT COUNT(*) FROM users WHERE role = 'Employee'"
        ).fetchone()[0]
        records = conn.execute(
            "SELECT COUNT(*) FROM patients"
        ).fetchone()[0]
        return patient_users, employees, records



def format_medical_sections(diagnosis="", symptoms="", vitals="", prescription=""):
    return "\n".join(
        (
            f"Diagnosis    : {diagnosis or 'N/A'}",
            f"Symptoms     : {symptoms or 'N/A'}",
            f"Vitals       : {vitals or 'N/A'}",
            f"Prescription : {prescription or 'N/A'}",
        )
    )


def add_patient(
    name,
    age,
    fee=0.0,
    patient_username="",
    diagnosis="",
    symptoms="",
    vitals="",
    prescription="",
):
    diagnosis = diagnosis or ""
    symptoms = symptoms or ""
    vitals = vitals or ""
    prescription = prescription or ""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    with sqlite3.connect(DB_FILE) as conn:
        cur = conn.execute(
            "INSERT INTO patients "
            "(name, age, diagnosis, symptoms, vitals, prescription, fee, "
            "patient_username, last_updated) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                name,
                age,
                diagnosis,
                symptoms,
                vitals,
                prescription,
                fee,
                patient_username,
                timestamp,
            ),
        )
        return cur.lastrowid


def get_patient_medical_details(patient_id):
    with sqlite3.connect(DB_FILE) as conn:
        return conn.execute(
            "SELECT diagnosis, symptoms, vitals, prescription "
            "FROM patients WHERE id = ?",
            (patient_id,),
        ).fetchone()


def get_all_patients(search_term=""):
    with sqlite3.connect(DB_FILE) as conn:
        if search_term:
            like = f"%{search_term}%"
            return conn.execute(
                "SELECT id, name, age, diagnosis, symptoms, vitals, prescription, "
                "fee, patient_username, last_updated "
                "FROM patients "
                "WHERE name LIKE ? OR diagnosis LIKE ? OR symptoms LIKE ? "
                "OR vitals LIKE ? OR prescription LIKE ? OR CAST(id AS TEXT) LIKE ? "
                "ORDER BY id DESC",
                (like, like, like, like, like, like),
            ).fetchall()
        return conn.execute(
            "SELECT id, name, age, diagnosis, symptoms, vitals, prescription, "
            "fee, patient_username, last_updated "
            "FROM patients ORDER BY id DESC"
        ).fetchall()


def update_patient(
    patient_id,
    name,
    age,
    fee=0.0,
    patient_username="",
    diagnosis="",
    symptoms="",
    vitals="",
    prescription="",
):
    diagnosis = diagnosis or ""
    symptoms = symptoms or ""
    vitals = vitals or ""
    prescription = prescription or ""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute(
            "UPDATE patients "
            "SET name = ?, age = ?, diagnosis = ?, symptoms = ?, vitals = ?, "
            "prescription = ?, fee = ?, patient_username = ?, last_updated = ? "
            "WHERE id = ?",
            (
                name,
                age,
                diagnosis,
                symptoms,
                vitals,
                prescription,
                fee,
                patient_username,
                timestamp,
                patient_id,
            ),
        )


def delete_patient(patient_id):
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("DELETE FROM patients WHERE id = ?", (patient_id,))


def get_patient_records_for_user(username, full_name):
    with sqlite3.connect(DB_FILE) as conn:
        return conn.execute(
            "SELECT id, name, age, diagnosis, symptoms, vitals, prescription, "
            "fee, last_updated "
            "FROM patients "
            "WHERE patient_username = ? OR LOWER(name) = LOWER(?) "
            "ORDER BY id DESC",
            (username, full_name),
        ).fetchall()



def build_receipt_text(
    patient_id,
    name,
    age,
    diagnosis,
    symptoms,
    vitals,
    prescription,
    fee,
    issued_by,
):
    return (
        "============================================\n"
        "            HOSPITAL NI ARCHEI              \n"
        "          OFFICIAL CLINIC RECEIPT           \n"
        "============================================\n"
        f"Receipt Date : {datetime.now().strftime('%Y-%m-%d %I:%M %p')}\n"
        f"Patient ID   : P{patient_id:04d}\n"
        f"Patient Name : {name}\n"
        f"Age          : {age}\n"
        "--------------------------------------------\n"
        "Medical Information:\n"
        f"{format_medical_sections(diagnosis, symptoms, vitals, prescription)}\n"
        f"Amount Due   : PHP {fee:,.2f}\n"
        "--------------------------------------------\n"
        f"Issued By    : {issued_by}\n"
        "============================================\n"
    )


def save_receipt_to_file(
    patient_id,
    name,
    age,
    diagnosis,
    symptoms,
    vitals,
    prescription,
    fee,
    issued_by,
):
    os.makedirs(RECEIPTS_DIR, exist_ok=True)
    filename = f"Receipt_P{patient_id:04d}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    filepath = os.path.join(RECEIPTS_DIR, filename)
    receipt_text = build_receipt_text(
        patient_id,
        name,
        age,
        diagnosis,
        symptoms,
        vitals,
        prescription,
        fee,
        issued_by,
    )

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(receipt_text)

    with open(filepath, "r", encoding="utf-8") as file:
        saved_content = file.read()

    return filepath, saved_content


def export_all_records_to_txt():
    records = get_all_patients()
    filepath = os.path.join(BASE_DIR, "patient_records_backup.txt")

    with open(filepath, "w", encoding="utf-8") as file:
        file.write("HOSPITAL NI ARCHEI - PATIENT RECORDS EXPORT\n")
        file.write(f"Exported: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write("=" * 72 + "\n")
        if not records:
            file.write("No patient records found.\n")
        for (
            pid,
            name,
            age,
            diagnosis,
            symptoms,
            vitals,
            prescription,
            fee,
            linked_user,
            updated,
        ) in records:
            file.write(
                f"ID: P{pid:04d} | Name: {name} | Age: {age}\n"
                f"{format_medical_sections(diagnosis, symptoms, vitals, prescription)}\n"
                f"Fee: PHP {fee:,.2f} | Updated: {updated}\n"
                + "-" * 72
                + "\n"
            )

    return filepath, len(records)