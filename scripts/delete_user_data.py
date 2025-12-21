import sqlite3

DB_PATH = "/home/fadilatou/sauki/sauki_1/sauki_ocr/database/kyc.db"

def delete_user(user_id: int):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM documents_kyc WHERE user_id = ?", (user_id,))
    cursor.execute("DELETE FROM users WHERE user_id = ?", (user_id,))

    conn.commit()
    conn.close()

if __name__ == "__main__":
    delete_user(user_id=1)