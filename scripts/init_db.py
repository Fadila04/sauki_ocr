import sqlite3
import pandas as pd
from pathlib import Path
from datetime import datetime

# Chemins
DB_PATH = Path("/home/fadilatou/sauki/sauki_1/sauki_ocr/database/kyc.db")
CSV_PATH = list(Path("/home/fadilatou/sauki/sauki_1/sauki_ocr/data/raw").glob("*.csv"))[0]


# Connexion SQLite
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Création de table
cursor.execute("""
CREATE TABLE IF NOT EXISTS documents_kyc (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id INTEGER,
    image_path TEXT,
    background_label INTEGER,
    status TEXT,
    created_at TEXT
)
""")

# Chargement du csv
df = pd.read_csv(CSV_PATH, sep=";")

# Renommage
df = df.rename(columns={
    "name": "document_id",
    "path": "image_path",
    "background": "background_label"
})

# Ajout colonnes KYC
df["status"] = "pending"
df["created_at"] = datetime.now().isoformat()

# Insertion DB
df.to_sql("documents_kyc", conn, if_exists="append", index=False)

conn.commit()
conn.close()

print("Base KYC créée et alimentée avec succés")


