import sqlite3
from datetime import datetime
from config import DB_PATH

HOSPITALS = [
    ("CityCare Hospital", "Lucknow", "+91-900000001"),
    ("Metro Multispeciality", "Kanpur", "+91-900000002"),
    ("LifeLine Clinic", "Varanasi", "+91-900000003")
]

# ---------------- CONNECTION ----------------
def get_connection():
    return sqlite3.connect(DB_PATH)

def get_cursor():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    return cur, con

# ---------------- INIT DB ----------------
def init_db():
    con = get_connection()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, email TEXT, phone TEXT,
        age INTEGER, gender TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS hospitals(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, city TEXT, phone TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS appointments(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER,
        hospital_id INTEGER,
        speciality TEXT,
        symptom_note TEXT,
        appt_date TEXT,
        created_at TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS bills(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER,
        items TEXT,
        amount REAL,
        created_at TEXT
    )
    """)

    cur.execute("SELECT COUNT(*) FROM hospitals")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO hospitals(name, city, phone) VALUES (?,?,?)",
            HOSPITALS
        )

    con.commit()
    con.close()

# ---------------- PATIENT ----------------
def create_or_get_patient(name, email, phone, age=None, gender=None):
    con = get_connection()
    cur = con.cursor()

    cur.execute("SELECT id FROM patients WHERE email=? OR phone=?", (email, phone))
    row = cur.fetchone()

    if row:
        pid = row[0]
        cur.execute(
            "UPDATE patients SET name=?, age=?, gender=? WHERE id=?",
            (name, age, gender, pid)
        )
    else:
        cur.execute(
            "INSERT INTO patients(name,email,phone,age,gender) VALUES(?,?,?,?,?)",
            (name, email, phone, age, gender)
        )
        pid = cur.lastrowid

    con.commit()
    con.close()
    return pid

# ---------------- HOSPITAL ----------------
def list_hospitals():
    cur, con = get_cursor()
    cur.execute("SELECT id,name,city,phone FROM hospitals")
    rows = cur.fetchall()
    con.close()
    return rows

# ---------------- APPOINTMENTS ----------------
def create_appointment(patient_id, hospital_id, speciality, notes, appt_date):
    cur, con = get_cursor()
    cur.execute("""
        INSERT INTO appointments
        (patient_id, hospital_id, speciality, symptom_note, appt_date, created_at)
        VALUES (?,?,?,?,?,?)
    """, (
        patient_id, hospital_id, speciality, notes,
        appt_date, datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))
    con.commit()
    con.close()

def get_last_appointment(patient_id):
    cur, con = get_cursor()
    cur.execute("""
        SELECT speciality, appt_date
        FROM appointments
        WHERE patient_id=?
        ORDER BY id DESC LIMIT 1
    """, (patient_id,))
    row = cur.fetchone()
    con.close()
    return row

# ---------------- BILLING ----------------
def create_bill(patient_id, items, amount):
    cur, con = get_cursor()
    cur.execute("""
        INSERT INTO bills(patient_id, items, amount, created_at)
        VALUES (?,?,?,?)
    """, (
        patient_id, items, amount,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))
    bill_id = cur.lastrowid
    con.commit()
    con.close()
    return bill_id

# ---------------- DASHBOARD ----------------
def get_all_patients():
    cur, con = get_cursor()
    cur.execute("SELECT id, name, email, phone FROM patients ORDER BY id DESC")
    rows = cur.fetchall()
    con.close()
    return rows

def get_all_appointments():
    cur, con = get_cursor()
    cur.execute("""
        SELECT p.name, a.speciality, h.name, a.appt_date
        FROM appointments a
        JOIN patients p ON a.patient_id = p.id
        JOIN hospitals h ON a.hospital_id = h.id
        ORDER BY a.id DESC
    """)
    rows = cur.fetchall()
    con.close()
    return rows

def get_all_bills():
    cur, con = get_cursor()
    cur.execute("""
        SELECT b.id, p.name, b.amount
        FROM bills b
        JOIN patients p ON b.patient_id = p.id
        ORDER BY b.id DESC
    """)
    rows = cur.fetchall()
    con.close()
    return rows

def get_dashboard_stats():
    cur, con = get_cursor()

    cur.execute("SELECT COUNT(*) FROM patients")
    patients = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM appointments")
    appointments = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM bills")
    bills = cur.fetchone()[0]

    cur.execute("SELECT COALESCE(SUM(amount),0) FROM bills")
    revenue = cur.fetchone()[0]

    con.close()
    return patients, appointments, bills, revenue
