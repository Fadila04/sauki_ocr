import pandas as pd
from pathlib import Path

DATA_PATH = Path("/home/fadilatou/sauki/sauki_1/sauki_ocr/data/raw")

def load_data():
    """
    Charge le fichier CSV
    """
    csv_files = list(DATA_PATH.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError("Aucun fichier CSV trouvé dans data")
    
    df = pd.read_csv(csv_files[0])
    return df

if __name__ == "__main__":
    df = load_data()
    print("Données chargées avec succès")
    print(df.head())
    print(df.info())