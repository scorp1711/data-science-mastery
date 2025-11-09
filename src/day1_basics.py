"""
Week 1 — Day 1: Core Python Refresher (No Pandas)

Run:
  python src/day1_basics.py --input data/temperatures_sample.csv --column TempC

Tasks:
  1) Implement read_csv_column() using the csv module (already scaffolded).
  2) Compute min, max, mean with pure Python (no numpy).
  3) (Then) Do the same with NumPy for comparison.
  4) Write a tiny report.txt with the results.
  5) (Optional) Plot Date vs TempC line chart (matplotlib).

Tip: Keep functions small and test incrementally.
"""

import argparse
import csv
from typing import List, Tuple

def read_csv_column(path: str, column: str) -> Tuple[List[str], List[float]]:
    """Return (dates, values) from a CSV file for the given numeric column.
    Assumes headers exist and 'Date' column is present.
    """
    dates: List[str] = []
    values: List[float] = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            dates.append(row.get('Date',''))
            raw = row.get(column, '')
            if raw == '' or raw is None:
                continue
            try:
                values.append(float(raw))
            except ValueError:
                # Skip non-numeric entries gracefully
                continue
    return dates, values

def compute_min_max_mean_py(values: List[float]) -> Tuple[float,float,float]:
    """Pure Python min / max / mean (no numpy)."""
    if not values:
        raise ValueError("Empty list provided")
    mn = values[0]
    mx = values[0]
    total = 0.0
    for v in values:
        if v < mn: mn = v
        if v > mx: mx = v
        total += v
    mean = total / len(values)
    return mn, mx, mean

def compute_min_max_mean_np(values: List[float]) -> Tuple[float,float,float]:
    """Same stats using NumPy for comparison."""
    try:
        import numpy as np
    except ImportError:
        raise SystemExit("NumPy not installed. Please `pip install numpy`." )
    arr = np.array(values, dtype=float)
    return float(arr.min()), float(arr.max()), float(arr.mean())

def write_report(path: str, column: str, n: int, mn: float, mx: float, mean: float):
    text = (
        f"Report for column '{column}'\n"
        f"Count: {n}\n"
        f"Min:   {mn:.3f}\n"
        f"Max:   {mx:.3f}\n"
        f"Mean:  {mean:.3f}\n"
    )
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f"Saved report -> {path}\n\n{text}")

def maybe_plot_line(dates: List[str], values: List[float], out_path: str):
    """Optional simple line plot with matplotlib (no styling specified)."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed; skipping plot.")
        return
    xs = list(range(len(values)))
    plt.figure()
    plt.plot(xs, values)
    plt.title("Temperature over time (index vs value)")
    plt.xlabel("Index (day order)")
    plt.ylabel("TempC")
    plt.savefig(out_path, bbox_inches='tight')
    print(f"Saved plot -> {out_path}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True, help='Path to CSV file')
    parser.add_argument('--column', required=True, help='Numeric column to analyze')
    parser.add_argument('--report', default='report.txt', help='Where to write the text report')
    parser.add_argument('--plot', default='', help='Optional path to save a line plot image (e.g., plots/temp_line.png)')
    args = parser.parse_args()

    dates, values = read_csv_column(args.input, args.column)
    if not values:
        raise SystemExit("No numeric values read; check --column name or file content.")

    mn, mx, mean = compute_min_max_mean_py(values)
    print(f"[Pure Python] min={mn:.3f}, max={mx:.3f}, mean={mean:.3f}")

    try:
        mn_np, mx_np, mean_np = compute_min_max_mean_np(values)
        print(f"[NumPy]       min={mn_np:.3f}, max={mx_np:.3f}, mean={mean_np:.3f}")
    except SystemExit as e:
        print(str(e))

    write_report(args.report, args.column, len(values), mn, mx, mean)

    if args.plot:
        os.makedirs(os.path.dirname(args.plot), exist_ok=True)
        maybe_plot_line(dates, values, args.plot)

if __name__ == '__main__':
    import os
    main()
