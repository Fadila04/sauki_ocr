from datetime import datetime

def make_kyc_decision(ocr_data, biometric_result):
    reasons = []

    # Vérification OCR
    required_fields = ["first_name", "last_name", "document_number", "expiry_date"]
    for field in required_fields:
        if field not in ocr_data or not ocr_data[field]:
            reasons.append(f"Missing OCR field: {field}")

    if reasons:
        return {
            "status": "MANUAL_REVIEW",
            "reasons": reasons
        }

    # Vérification date d'expiration
    expiry_date = datetime.strptime(ocr_data["expiry_date"], "%Y-%m-%d")
    if expiry_date < datetime.now():
        return {
            "status": "REJECTED",
            "reasons": ["Document expired"]
        }

    # Vérification biométrique
    if biometric_result["score"] is None:
        return {
            "status": "MANUAL_REVIEW",
            "reasons": ["Biometric inconclusive"]
        }

    if biometric_result["score"] < 0.6:
        return {
            "status": "MANUAL_REVIEW",
            "reasons": ["Low biometric similarity"]
        }

    return {
        "status": "APPROVED",
        "reasons": ["Identity successfully verified"]
    }
