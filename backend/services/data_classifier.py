def classify_identity_files(document_file, selfie_file, document_type):
    return {
        "document": {
            "type": document_type,
            "category": "IDENTITY_DOCUMENT"
        },
        "selfie": {
            "type": "selfie",
            "category": "BIOMETRIC_IMAGE"
        }
    }