# Connexion base de données
import sqlite3

DB_PATH = "/home/fadilatou/sauki/sauki_1/sauki_ocr/database/kyc.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn