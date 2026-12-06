import os
import sys
import matplotlib.pyplot as plt
import pandas as pd


def main():
    lines = [line.strip() for line in sys.stdin if line.strip()]
    if not lines:
        return

    n = int(lines[0])
    rows = []
    for line in lines[1 : 1 + n]:
        parts = line.split()
        category = parts[0]
        amount = float(parts[1])
        rows.append({"category": category, "amount": amount})

    df = pd.DataFrame(rows, columns=["category", "amount"])
    summary = (
        df.groupby("category", as_index=False)
        .agg(total_sales=("amount", "sum"), avg_sales=("amount", "mean"), count=("amount", "count"))
        .sort_values(by="total_sales", ascending=False)
        .reset_index(drop=True)
    )

    out_dir = os.path.dirname(os.path.abspath(__file__))
    plt.figure(figsize=(8, 4.5))
    plt.bar(summary["category"], summary["total_sales"])
    plt.title("Total Sales by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Sales")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "category_sales.png"), dpi=150)
    plt.close()

    for _, row in summary.iterrows():
        print(
            f"{row['category']} | Total: {row['total_sales']:.2f} | Avg: {row['avg_sales']:.2f} | Orders: {int(row['count'])}"
        )
    print(f"Top Category: {summary.loc[0, 'category']} ({summary.loc[0, 'total_sales']:.2f})")
    print("Saved: category_sales.png")


if __name__ == "__main__":
    main()
