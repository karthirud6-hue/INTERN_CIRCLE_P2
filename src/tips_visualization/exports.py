"""Export the chart suite as PNG files."""

from collections.abc import Callable
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.figure import Figure

from tips_visualization.data import prepare_tips
from tips_visualization.plots import (
    plot_bill_histogram,
    plot_bill_vs_tip,
    plot_correlation_heatmap,
    plot_dashboard,
    plot_tip_boxplot,
    plot_tip_percentage_by_day,
)

CHARTS: dict[str, Callable[[pd.DataFrame], Figure]] = {
    "01_histogram_total_bill": plot_bill_histogram,
    "02_boxplot_tip_by_time": plot_tip_boxplot,
    "03_bar_tip_pct_by_day": plot_tip_percentage_by_day,
    "04_scatter_bill_vs_tip": plot_bill_vs_tip,
    "05_heatmap_correlations": plot_correlation_heatmap,
    "tips_dashboard": plot_dashboard,
}


def export_figures(
    frame: pd.DataFrame, output_dir: str | Path = "charts"
) -> dict[str, Path]:
    """Save each chart as a PNG and return the output paths by chart name."""
    tips = prepare_tips(frame)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    saved: dict[str, Path] = {}

    for name, plotter in CHARTS.items():
        figure = plotter(tips)
        path = destination / f"{name}.png"
        try:
            figure.savefig(path, dpi=150, bbox_inches="tight")
        finally:
            plt.close(figure)
        saved[name] = path

    return saved
