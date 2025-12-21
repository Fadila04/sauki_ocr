import re
from services.ocr.date_normalize import normalize_date

def parse_passport_text(lines):
    data = {}

    for line in lines:
        line_upper = line.upper()

        # Nom
        if "SURNAME" in line_upper:
            data["last_name"] = line.split()[-1]

        # Prénom
        if "GIVEN" in line_upper:
            data["first_name"] = line.split()[-1]

        # Numéro de document
        if "PASSPORT" in line_upper or "DOCUMENT" in line_upper:
            match = re.search(r"[A-Z0-9]{6,}", line_upper)
            if match:
                data["document_number"] = match.group()

        # Date d'émission
        if "ISSUE" in line_upper:
            date_match = re.search(
                r"\d{2}[\/\-\s]?\w{3}[\/\-\s]?\d{4}|\d{4}[\/\-]\d{2}[\/\-]\d{2}",
                line_upper
            )
            if date_match:
                data["issue_date"] = date_match.group()

        # Date d'expiration
        if "EXPIR" in line_upper or "VALID" in line_upper:
            date_match = re.search(
                r"\d{2}[\/\-\s]?\w{3}[\/\-\s]?\d{4}|\d{4}[\/\-]\d{2}[\/\-]\d{2}",
                line_upper
            )
            if date_match:
                data["expiry_date"] = date_match.group()

        # Normalisation des dates
        if "issue_date" in data:
            data["issue_date"] = normalize_date(data["issue_date"])

        if "expiry_date" in data:
            data["expiry_date"] = normalize_date(data["expiry_date"])

    return data




