import sqlite3

DB_PATH = "/home/fadilatou/sauki/sauki_1/sauki_ocr/database/kyc.db"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Table utilisateur (consentement)
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    consent_given INTEGER,
    consent_date TEXT
)
""")

# Table documents KYC (liée utilisateur)
cursor.execute("""
CREATE TABLE IF NOT EXISTS documents_kyc (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    document_id INTEGER,
    image_path TEXT,
    background_label INTEGER,
    status TEXT,
    created_at TEXT,
    FOREIGN KEY(user_id) REFERENCES users(user_id)
)
""")

# Table logs RGPD
cursor.execute("""
CREATE TABLE IF NOT EXISTS kyc_logs (
    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id INTEGER,
    action TEXT,
    timestamp TEXT
)
""")

conn.commit()
conn.close()

print("Schéma RGPD appliqué avec succès")
