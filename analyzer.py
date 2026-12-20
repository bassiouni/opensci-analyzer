import argparse
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats


def analyze_dataset(filepath: str, x_col: str, y_col: str, output_img: str = "analysis_plot.png"):
    """Load a CSV dataset, compute statistics, and generate a publication-ready plot."""
    df = pd.read_csv(filepath)

    if x_col not in df.columns or y_col not in df.columns:
        raise ValueError(f"Columns '{x_col}' or '{y_col}' not found in dataset.")

    print("=== Descriptive Statistics ===")
    print(df[[x_col, y_col]].describe().round(4))
    print("\n=== Correlation Analysis ===")

    r_val, p_val = stats.pearsonr(df[x_col], df[y_col])
    slope, intercept, _, _, _ = stats.linregress(df[x_col], df[y_col])

    print(f"Pearson r: {r_val:.4f}")
    print(f"p-value:   {p_val:.4e}")
    print(f"Linear Fit: y = {slope:.4f}x + {intercept:.4f}")

    # Generate high-resolution plot
    plt.figure(figsize=(8, 5), dpi=300)
    plt.scatter(df[x_col], df[y_col], color="#1f77b4", label="Observed Data", zorder=3)
    plt.plot(
        df[x_col],
        slope * df[x_col] + intercept,
        color="#d62728",
        linestyle="--",
        label=f"Linear Fit (r={r_val:.2f})",
        zorder=2,
    )

    plt.title(f"Scientific Data Analysis: {y_col} vs {x_col}", fontsize=13, fontweight="bold")
    plt.xlabel(x_col, fontsize=11)
    plt.ylabel(y_col, fontsize=11)
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_img)
    print(f"\nPlot saved successfully to: {output_img}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="OpenSci Analyzer: Scientific Data Analysis CLI")
    parser.add_argument("filepath", help="Path to the input CSV file")
    parser.add_argument("--x", required=True, help="Column name for X-axis variable")
    parser.add_argument("--y", required=True, help="Column name for Y-axis variable")
    parser.add_argument("--out", default="analysis_plot.png", help="Output filename for the plot")

    args = parser.parse_args()
    analyze_dataset(args.filepath, args.x, args.y, args.out)
