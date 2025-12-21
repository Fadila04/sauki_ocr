from fastapi import FastAPI, HTTPException
from api.database import get_db
from api.schema import DocumentKYC, StatusUpdate

app = FastAPI(title="KYC API")

@app.get("/documents/pending")
def get_pending_documents():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, document_id, image_path, status
    FROM documents_kyc
    WHERE status = 'pending'
    """)
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]


@app.get("/documents/{doc_id}")
def get_document(doc_id: int):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, document_id, image_path, status
    FROM documents_kyc
    WHERE id = ?
    """, (doc_id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        raise HTTPException(status_code=404, detail="Document not found")

    return dict(row)


@app.put("/documents/{doc_id}/status")
def update_status(doc_id: int, payload: StatusUpdate):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE documents_kyc
    SET status = ?
    WHERE id = ?
    """, (payload.status, doc_id))

    conn.commit()
    conn.close()

    return {"message": "Status updated"}