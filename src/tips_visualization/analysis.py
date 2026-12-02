"""Descriptive metrics for the tips dataset."""

import pandas as pd

from tips_visualization.data import prepare_tips


def summarize_tips(frame: pd.DataFrame) -> dict[str, int | float]:
    """Return headline sample size, bill, tip, and correlation metrics."""
    tips = prepare_tips(frame)
    return {
        "meals": int(len(tips)),
        "median_bill": float(tips["total_bill"].median()),
        "mean_tip_pct": float(tips["tip_pct"].mean()),
        "median_tip_pct": float(tips["tip_pct"].median()),
        "bill_tip_correlation": float(tips["total_bill"].corr(tips["tip"])),
    }
