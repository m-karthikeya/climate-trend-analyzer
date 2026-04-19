#data_loader
import pandas as pd

def load_data(file_path: str) -> pd.DataFrame:
    """
    Load climate dataset from CSV file
    """
    try:
        df = pd.read_csv(file_path)
        print(f"[INFO] Data loaded successfully: {df.shape}")
        return df
    except Exception as e:
        print(f"[ERROR] Failed to load data: {e}")
        raise