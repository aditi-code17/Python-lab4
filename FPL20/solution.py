import pandas as pd


def main():
    n = int(input().strip())
    rows = []
    for _ in range(n):
        parts = input().strip().split()
        rows.append({
            "name": parts[0],
            "marks": int(parts[1]),
            "attendance": float(parts[2]),
        })

    df = pd.DataFrame(rows, columns=["name", "marks", "attendance"])
    eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].copy()

    if eligible.empty:
        print("No Eligible Students")
        return

    eligible = eligible.sort_values(
        by=["marks", "name"], ascending=[False, True]
    ).reset_index(drop=True)

    for _, row in eligible.iterrows():
        print(f"{row['name']} {int(row['marks'])} {row['attendance']}")
    print(f"Eligible Count: {len(eligible)}")


if __name__ == "__main__":
    main()
