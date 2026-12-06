import sys
import numpy as np
import pandas as pd


def main():
    lines = [line.rstrip("\r\n") for line in sys.stdin if line.strip()]
    if not lines:
        return

    n = int(lines[0].strip())
    rows = []
    for line in lines[1 : 1 + n]:
        parts = [p.strip() for p in line.split(",")]
        name = parts[0] if len(parts) > 0 and parts[0] else "Unknown"

        age_raw = parts[1] if len(parts) > 1 else ""
        try:
            age = float(age_raw) if age_raw else np.nan
        except ValueError:
            age = np.nan

        score_raw = parts[2] if len(parts) > 2 else ""
        try:
            score = float(score_raw) if score_raw else np.nan
        except ValueError:
            score = np.nan

        rows.append({"name": name, "age": age, "score": score})

    df = pd.DataFrame(rows, columns=["name", "age", "score"])
    initial_count = len(df)
    df = df.drop_duplicates().reset_index(drop=True)
    duplicates_removed = initial_count - len(df)

    missing_before = int(df.isna().sum().sum())

    if df["age"].notna().any():
        df["age"] = df["age"].fillna(df["age"].median())
    else:
        df["age"] = 0.0

    if df["score"].notna().any():
        df["score"] = df["score"].fillna(df["score"].mean())
    else:
        df["score"] = 0.0

    df["age"] = df["age"].round(1)
    df["score"] = df["score"].round(2)

    print(f"Rows Before Dedup: {initial_count}")
    print(f"Duplicates Removed: {duplicates_removed}")
    print(f"Missing Values Imputed: {missing_before}")
    print("Cleaned Data:")
    for _, row in df.iterrows():
        print(f"{row['name']} | Age: {row['age']:.1f} | Score: {row['score']:.2f}")


if __name__ == "__main__":
    main()
