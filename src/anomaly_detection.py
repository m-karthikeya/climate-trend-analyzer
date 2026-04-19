#anomaly_detection
import numpy as np

def detect_anomalies(df):
    """
    Detect anomalies using Z-score method
    """
    df = df.copy()

    mean = df['temperature'].mean()
    std = df['temperature'].std()

    df['z_score'] = (df['temperature'] - mean) / std

    # Mark anomalies
    df['anomaly'] = df['z_score'].apply(lambda x: 1 if abs(x) > 2 else 0)

    num_anomalies = df['anomaly'].sum()
    print(f"[INFO] Anomalies detected: {num_anomalies}")

    return df