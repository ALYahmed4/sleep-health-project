"""Step 2: clean the dataset and save a new CSV."""
import pandas as pd

RAW_PATH = "data/Sleep_health_and_lifestyle_dataset.csv"
CLEAN_PATH = "data/sleep_clean.csv"


def main():
    df = pd.read_csv(RAW_PATH)

    # "Normal" and "Normal Weight" mean the same thing -> merge them
    df["BMI Category"] = df["BMI Category"].replace({"Normal Weight": "Normal"})

    # Split "126/83" into two numeric columns
    bp = df["Blood Pressure"].str.split("/", expand=True).astype(int)
    df["Systolic"] = bp[0]
    df["Diastolic"] = bp[1]

    df.to_csv(CLEAN_PATH, index=False)
    print(f"Saved {len(df)} rows to {CLEAN_PATH}")


if __name__ == "__main__":
    main()
