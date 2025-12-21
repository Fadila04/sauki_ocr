from datetime import datetime

MONTHS = {
    "JAN": "01", "FEB": "02", "MAR": "03", "APR": "04",
    "MAY": "05", "JUN": "06", "JUL": "07", "AUG": "08",
    "SEP": "09", "OCT": "10", "NOV": "11", "DEC": "12"
}

def normalize_date(date_str):
    """
    Convertit une date OCR en format ISO YYYY-MM-DD
    """
    if not date_str:
        return None

    date_str = date_str.strip().upper()

    # Format: YYYY-MM-DD ou YYYY/MM/DD
    for fmt in ("%Y-%m-%d", "%Y/%m/%d"):
        try:
            return datetime.strptime(date_str, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass

    # Format: DD-MM-YYYY ou DD/MM/YYYY
    for fmt in ("%d-%m-%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(date_str, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass

    # Format: 12 JUN 2018
    parts = date_str.split()
    if len(parts) == 3 and parts[1] in MONTHS:
        day = parts[0]
        month = MONTHS[parts[1]]
        year = parts[2]
        return f"{year}-{month}-{day.zfill(2)}"

    return None
