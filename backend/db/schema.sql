CREATE TABLE IF NOT EXISTS ocr_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id INTEGER,
    raw_text TEXT,
    parsed_data TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS biometric_checks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id INTEGER,
    similarity_score REAL,
    match BOOLEAN,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
