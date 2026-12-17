"""Step 1: load the dataset and look at it."""
import pandas as pd

DATA_PATH = "data/Sleep_health_and_lifestyle_dataset.csv"


def main():
    df = pd.read_csv(DATA_PATH)

    print("Shape (rows, columns):", df.shape)
    print("\nFirst 5 rows:")
    print(df.head())

    print("\nColumn types:")
    print(df.dtypes)

    print("\nMissing values per column:")
    print(df.isna().sum())

    print("\nSummary statistics:")
    print(df.describe())

    print("\nBMI Category values:")
    print(df["BMI Category"].value_counts())


if __name__ == "__main__":
    main()
