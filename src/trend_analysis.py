#trend_analysis
import numpy as np
from sklearn.linear_model import LinearRegression

def compute_trend(df):
    """
    Add trend line using linear regression
    """
    df = df.copy()

    # Create time index
    df['time_index'] = np.arange(len(df))

    X = df[['time_index']]
    y = df['temperature']

    model = LinearRegression()
    model.fit(X, y)

    df['trend'] = model.predict(X)

    print("[INFO] Trend analysis completed")
    return df, model