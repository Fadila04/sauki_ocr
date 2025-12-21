import sqlite3
import json

def save_ocr_result(document_id, raw_text, parsed_data):
    conn = sqlite3.connect("db/kyc.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO ocr_results (document_id, raw_text, parsed_data)
        VALUES (?, ?, ?)
    """, (document_id, raw_text, json.dumps(parsed_data)))

    conn.commit()
    conn.close()


def save_biometric_result(document_id, score, match):
    conn = sqlite3.connect("db/kyc.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO biometric_checks (document_id, similarity_score, match)
        VALUES (?, ?, ?)
    """, (document_id, score, match))

    conn.commit()
    conn.close()


def log_kyc_action(document_id, action):
    conn = sqlite3.connect("db/kyc.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO kyc_logs (document_id, action)
        VALUES (?, ?)
    """, (document_id, action))

    conn.commit()
    conn.close()
