"""Command-line entry point for generating the tips charts."""

import argparse
from pathlib import Path
from collections.abc import Sequence

from tips_visualization.analysis import summarize_tips
from tips_visualization.data import load_tips
from tips_visualization.exports import export_figures


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Summarize the tips dataset and export its charts."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("charts"),
        help="directory where PNG charts are saved (default: charts)",
    )
    arguments = parser.parse_args(argv)

    tips = load_tips()
    summary = summarize_tips(tips)
    print(f"Meals: {summary['meals']}")
    print(f"Median bill: ${summary['median_bill']:.2f}")
    print(f"Mean tip percentage: {summary['mean_tip_pct']:.1f}%")
    print(f"Bill-tip correlation: {summary['bill_tip_correlation']:.2f}")

    saved = export_figures(tips, arguments.output_dir)
    for path in saved.values():
        print(f"Saved {path}")
    return 0
