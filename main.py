#main
from src.data_loader import load_data
from src.preprocessing import preprocess
from src.eda import plot_temperature
from src.trend_analysis import compute_trend
from src.anomaly_detection import detect_anomalies
from src.forecasting import forecast_temperature
from src.visualization import plot_trend, plot_anomalies, plot_forecast
from src.combine_plots import combine_plots


def main():
    print("=== Climate Trend Analyzer ===")

    # -------------------------------
    # Step 1: Load Data
    # -------------------------------
    df = load_data("data/raw/climate_data.csv")

    # -------------------------------
    # Step 2: Preprocess Data
    # -------------------------------
    df = preprocess(df)

    print("[INFO] Data after preprocessing:", df.head())

    # -------------------------------
    # Step 3: Exploratory Analysis
    # -------------------------------
    plot_temperature(df)

    # -------------------------------
    # Step 4: Trend Analysis
    # -------------------------------
    df, model = compute_trend(df)
    plot_trend(df)

    # -------------------------------
    # Step 5: Anomaly Detection
    # -------------------------------
    df = detect_anomalies(df)
    plot_anomalies(df)

    # -------------------------------
    # Step 6: Forecasting
    # -------------------------------
    forecast_values = forecast_temperature(df, steps=10)

    if forecast_values is not None:
        print("\n[INFO] Forecasted Values:")
        print(forecast_values)

        plot_forecast(df, forecast_values)

    # -------------------------------
    # Final Output
    # -------------------------------
    print("\n=== Analysis Completed Successfully ===")
    # Combine plots (silent)
    combine_plots()

if __name__ == "__main__":
    main()

