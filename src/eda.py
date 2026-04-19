#eda
import matplotlib.pyplot as plt
import os

def plot_temperature(df):
    os.makedirs("outputs/plots", exist_ok=True)

    plt.figure(figsize=(10, 5))
    plt.plot(df['date'], df['temperature'])
    plt.title("Temperature Over Time")
    plt.xlabel("Date")
    plt.ylabel("Temperature")

    plt.savefig("outputs/plots/temperature_trend.png")
    plt.show()   # 👈 ADDED
    plt.close()