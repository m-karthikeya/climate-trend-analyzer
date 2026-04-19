#combine_plots
import matplotlib.pyplot as plt
import os

def combine_plots():
    os.makedirs("outputs/plots", exist_ok=True)

    img_paths = [
        "outputs/plots/temperature_trend.png",
        "outputs/plots/trend_analysis.png",
        "outputs/plots/anomalies.png",
        "outputs/plots/forecast.png"
    ]

    images = []

    for path in img_paths:
        if os.path.exists(path):
            images.append(plt.imread(path))

    # Only create 4-in-1
    if len(images) >= 4:
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))

        idx = 0
        for i in range(2):
            for j in range(2):
                axes[i][j].imshow(images[idx])
                axes[i][j].axis('off')
                idx += 1

        plt.tight_layout()
        plt.savefig("outputs/plots/combined_4in1.png")
        plt.close()

    print("[INFO] Combined image (4-in-1) saved")