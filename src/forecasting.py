#forecasting
from statsmodels.tsa.arima.model import ARIMA
import warnings

warnings.filterwarnings("ignore")

def forecast_temperature(df, steps=30):
    """
    Forecast future temperature values
    """
    series = df['temperature']

    try:
        model = ARIMA(series, order=(2, 1, 2))
        model_fit = model.fit()

        forecast_values = model_fit.forecast(steps=steps)

        print("[INFO] Forecast generated")
        return forecast_values

    except Exception as e:
        print(f"[ERROR] Forecasting failed: {e}")
        return None