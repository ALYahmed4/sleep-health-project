"""Step 3: analyse the cleaned data and save charts to outputs/."""
import os

import matplotlib
matplotlib.use("Agg")  # save charts to files, no window needed
import matplotlib.pyplot as plt
import pandas as pd

CLEAN_PATH = "data/sleep_clean.csv"
OUT_DIR = "outputs"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    df = pd.read_csv(CLEAN_PATH)

    # 1. Average sleep duration by occupation
    by_job = df.groupby("Occupation")["Sleep Duration"].mean().sort_values()
    by_job.plot(kind="barh", figsize=(8, 5), color="#4c72b0")
    plt.title("Average Sleep Duration by Occupation")
    plt.xlabel("Hours of sleep")
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/sleep_by_occupation.png", dpi=150)
    plt.close()

    # 2. Stress level vs quality of sleep
    df.groupby("Stress Level")["Quality of Sleep"].mean().plot(
        kind="line", marker="o", figsize=(7, 4), color="#dd8452"
    )
    plt.title("Quality of Sleep by Stress Level")
    plt.xlabel("Stress level")
    plt.ylabel("Average sleep quality")
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/quality_vs_stress.png", dpi=150)
    plt.close()

    # 3. Correlation heatmap of the numeric columns
    corr = df.drop(columns=["Person ID"]).select_dtypes("number").corr()
    fig, ax = plt.subplots(figsize=(8, 6))
    im = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr)), corr.columns, rotation=45, ha="right")
    ax.set_yticks(range(len(corr)), corr.columns)
    fig.colorbar(im)
    ax.set_title("Correlation Between Numeric Columns")
    fig.tight_layout()
    fig.savefig(f"{OUT_DIR}/correlation_heatmap.png", dpi=150)
    plt.close(fig)

    print("Charts saved in the outputs/ folder")


if __name__ == "__main__":
    main()
