#visualization
import matplotlib.pyplot as plt
import os

def plot_trend(df):
    os.makedirs("outputs/plots", exist_ok=True)

    plt.figure(figsize=(10, 5))
    plt.plot(df['date'], df['temperature'], label="Actual")
    plt.plot(df['date'], df['trend'], label="Trend")

    plt.legend()
    plt.title("Temperature Trend Analysis")

    plt.savefig("outputs/plots/trend_analysis.png")
    plt.show()   
    plt.close()


def plot_anomalies(df):
    os.makedirs("outputs/plots", exist_ok=True)

    plt.figure(figsize=(10, 5))
    plt.plot(df['date'], df['temperature'], label="Temperature")

    anomalies = df[df['anomaly'] == 1]
    plt.scatter(anomalies['date'], anomalies['temperature'], label="Anomalies")

    plt.legend()
    plt.title("Anomaly Detection")

    plt.savefig("outputs/plots/anomalies.png")
    plt.show()   
    plt.close()


def plot_forecast(df, forecast_values):
    os.makedirs("outputs/plots", exist_ok=True)

    plt.figure(figsize=(10, 5))
    plt.plot(df['temperature'], label="Historical")

    future_index = range(len(df), len(df) + len(forecast_values))
    plt.plot(future_index, forecast_values, label="Forecast")

    plt.legend()
    plt.title("Temperature Forecast")

    plt.savefig("outputs/plots/forecast.png")
    plt.show()   
    plt.close()