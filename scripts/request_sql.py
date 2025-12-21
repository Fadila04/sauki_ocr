import sqlite3
import pandas as pd


DB_PATH = ("/home/fadilatou/sauki/sauki_1/sauki_ocr/database/kyc.db")
conn = sqlite3.connect(DB_PATH)

def get_pending_documents():
    """
    Récupère les documents KYC en attente
    """
    query = """
    SELECT *
    FROM documents_kyc
    WHERE status = 'pending';
    """
    df = pd.read_sql(query, conn)
    return df



def get_risky_documents():
    """
    Documents potentiellement invalides (background = 0)
    """
    query = """
    SELECT *
    FROM documents_kyc
    WHERE background_label = 0;
    """
    df = pd.read_sql(query, conn)
    return df


def get_image_url():
    """
    Récupére le chemin d'image"""
    query = """
    SELECT document_id, image_path
    FROM documents_kyc
    WHERE status = 'pending';
    """
    df = pd.read_sql(query, conn)
    return df


def background_label():
    """ Statistique des label"""
    query = """
    SELECT background_label, COUNT(*) as total
    FROM documents_kyc
    GROUP BY background_label;
    """
    df = pd.read_sql(query, conn)
    return df


if __name__ == "__main__":
    pending = get_pending_documents()
    risky = get_risky_documents()
    image = get_image_url()
    stats = background_label()

    print(" Documents en attente :")
    print(pending.head())
    conn.close()

    print("\n Documents à risque :")
    print(risky.head())
