import sqlite3
from datetime import datetime

DB_PATH = "/home/fadilatou/sauki/sauki_1/sauki_ocr/database/kyc.db"

def create_user(consent_given: int):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO users (consent_given, consent_date)
    VALUES (?, ?)
    """, (consent_given, datetime.now().isoformat()))

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_user(consent_given=1)



