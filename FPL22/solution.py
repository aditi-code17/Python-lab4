import os
import sys
import matplotlib.pyplot as plt
import pandas as pd


def main():
    lines = [line.strip() for line in sys.stdin if line.strip()]
    if not lines:
        return

    n = int(lines[0])
    months = []
    sales = []
    for line in lines[1 : 1 + n]:
        parts = line.split()
        months.append(parts[0])
        sales.append(float(parts[1]))

    df = pd.DataFrame({"month": months, "sales": sales})
    out_dir = os.path.dirname(os.path.abspath(__file__))

    # Line chart
    plt.figure(figsize=(8, 4.5))
    plt.plot(df["month"], df["sales"], marker="o", linewidth=2)
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    line_path = os.path.join(out_dir, "sales_line.png")
    plt.savefig(line_path, dpi=150)
    plt.close()

    # Bar chart
    plt.figure(figsize=(8, 4.5))
    plt.bar(df["month"], df["sales"])
    plt.title("Monthly Sales Comparison")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    bar_path = os.path.join(out_dir, "sales_bar.png")
    plt.savefig(bar_path, dpi=150)
    plt.close()

    best_idx = df["sales"].idxmax()
    worst_idx = df["sales"].idxmin()
    print(f"Total Sales: {df['sales'].sum():.2f}")
    print(f"Average Sales: {df['sales'].mean():.2f}")
    print(f"Highest Month: {df.loc[best_idx, 'month']} ({df.loc[best_idx, 'sales']:.2f})")
    print(f"Lowest Month: {df.loc[worst_idx, 'month']} ({df.loc[worst_idx, 'sales']:.2f})")
    print("Saved: sales_line.png, sales_bar.png")


if __name__ == "__main__":
    main()
