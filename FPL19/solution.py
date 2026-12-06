import numpy as np


def main():
    n = int(input().strip())
    values = list(map(int, input().strip().split()))[:n]
    arr = np.array(values)

    print(f"Max: {arr.max()}")
    print(f"Min: {arr.min()}")
    print(f"Mean: {arr.mean():.2f}")
    print(f"Sliced (1, 3, 5, ...): {arr[1::2].tolist()}")
    print(f"Plus 5: {(arr + 5).tolist()}")


if __name__ == "__main__":
    main()
