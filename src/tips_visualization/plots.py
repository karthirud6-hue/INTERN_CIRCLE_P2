"""Reusable charts for the tips dataset."""

import matplotlib.pyplot as plt
import seaborn as sns

from tips_visualization.data import prepare_tips

MEAL_COLORS = {"Lunch": "#E69F00", "Dinner": "#0072B2"}
MEAL_ORDER = ["Lunch", "Dinner"]
DAY_ORDER = ["Thur", "Fri", "Sat", "Sun"]
NEUTRAL = "#4D4D4D"


def _configure_plot_style() -> None:
    sns.set_theme(style="whitegrid", font_scale=1.1)
    plt.rcParams["axes.titleweight"] = "bold"
    plt.rcParams["text.parse_math"] = False


def plot_bill_histogram(frame):
    """Plot total bill distributions split by meal time."""
    tips = prepare_tips(frame)
    _configure_plot_style()
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.histplot(
        data=tips,
        x="total_bill",
        hue="time",
        hue_order=MEAL_ORDER,
        palette=MEAL_COLORS,
        multiple="stack",
        binwidth=2.5,
        binrange=(0, 52.5),
        edgecolor="white",
        linewidth=1,
        ax=ax,
    )
    share_10_25 = tips["total_bill"].between(10, 25).mean() * 100
    ax.axvspan(10, 25, color="grey", alpha=0.08, zorder=0)
    ax.set_title(f"{share_10_25:.0f}% of bills fall between $10 and $25")
    ax.set_xlabel("Total bill (USD)")
    ax.set_ylabel("Number of meals")
    ax.set_xlim(0, 52.5)
    legend = ax.get_legend()
    if legend is not None:
        legend.set_title("Meal")
    fig.tight_layout()
    return fig
