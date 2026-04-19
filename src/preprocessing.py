#preprocessing
import pandas as pd

def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    print("[DEBUG] Columns:", df.columns.tolist())

    # Clean column names
    df.columns = [col.strip() for col in df.columns]

    # Filter for one region
    df = df[df['Entity'] == 'World']

    # Rename columns
    df = df.rename(columns={
        'Year': 'year',
        'Average': 'temperature'
    })

    # Create date column
    df['date'] = pd.to_datetime(df['year'], format='%Y')

    # Sort
    df = df.sort_values('date')

    # Keep required columns
    df = df[['date', 'temperature']]

    # Fill missing values (FIXED)
    df = df.ffill()

    print("[INFO] Preprocessing completed")
    return df