import sqlite3
from pathlib import Path

DB_PATH = "/home/fadilatou/sauki/sauki_1/sauki_ocr/database/kyc.db"
IMAGE_BASE_PATH = Path("/home/fadilatou/sauki/sauki_1/sauki_ocr/data/raw")

def clean_and_update_kyc_data():
    """
    Applique les règles métier KYC :
    - vérifie l'existence des images
    - met à jour le statut
    - homogénéise les chemins
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Récupération de tous les documents
    cursor.execute("""
    SELECT document_id, image_path, background_label
    FROM documents_kyc
    """)
    rows = cursor.fetchall()

    for document_id, image_path, background_label in rows:

        full_image_path = IMAGE_BASE_PATH / image_path

        # Règle 1 : image manquante
        if not full_image_path.exists():
            status = "rejected"

        # Règle 2 : mauvaise qualité
        elif background_label == 0:
            status = "to_review"

        # Règle 3 : image exploitable
        else:
            status = "valid_for_analysis"

        # Mise à jour du statut
        cursor.execute("""
        UPDATE documents_kyc
        SET status = ?
        WHERE id = ?
        """, (status, document_id))

        # Insertion du log RGPD
        cursor.execute("""
        INSERT INTO kyc_logs (document_id, action, timestamp)
        VALUES (?, ?, datetime('now'))
        """, (document_id, status))


    conn.commit()
    conn.close()

    print("Nettoyage KYC terminé avec succès")

if __name__ == "__main__":
    clean_and_update_kyc_data()
