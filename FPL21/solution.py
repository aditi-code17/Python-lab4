import pandas as pd


def main():
    n = int(input().strip())
    rows = []
    for _ in range(n):
        parts = input().strip().split()
        rows.append({
            "department": parts[0],
            "employee": parts[1],
            "salary": float(parts[2]),
        })

    df = pd.DataFrame(rows, columns=["department", "employee", "salary"])
    grouped = (
        df.groupby("department", as_index=False)
        .agg(total_salary=("salary", "sum"), avg_salary=("salary", "mean"))
        .sort_values(by="department", ascending=True)
        .reset_index(drop=True)
    )

    for _, row in grouped.iterrows():
        print(
            f"{row['department']} | Total: {row['total_salary']:.2f} | Avg: {row['avg_salary']:.2f}"
        )


if __name__ == "__main__":
    main()
