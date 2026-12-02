"""Reusable charts for the tips dataset."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.axes import Axes
from matplotlib.figure import Figure

from tips_visualization.data import prepare_tips

MEAL_COLORS = {"Lunch": "#E69F00", "Dinner": "#0072B2"}
MEAL_ORDER = ["Lunch", "Dinner"]
DAY_ORDER = ["Thur", "Fri", "Sat", "Sun"]
NEUTRAL = "#4D4D4D"


def _configure_plot_style() -> None:
    sns.set_theme(style="whitegrid", font_scale=1.1)
    plt.rcParams["axes.titleweight"] = "bold"
    plt.rcParams["text.parse_math"] = False


def _draw_bill_histogram(ax: Axes, tips: pd.DataFrame) -> None:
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


def plot_bill_histogram(frame: pd.DataFrame) -> Figure:
    """Plot total bill distributions split by meal time."""
    tips = prepare_tips(frame)
    _configure_plot_style()
    fig, ax = plt.subplots(figsize=(10, 6))
    _draw_bill_histogram(ax, tips)
    fig.tight_layout()
    return fig


def _draw_tip_boxplot(ax: Axes, tips: pd.DataFrame) -> None:
    sns.boxplot(
        data=tips,
        x="time",
        y="tip",
        order=MEAL_ORDER,
        hue="time",
        hue_order=MEAL_ORDER,
        palette=MEAL_COLORS,
        legend=False,
        width=0.5,
        linewidth=1.5,
        ax=ax,
    )
    medians = tips.groupby("time", observed=True)["tip"].median()
    if "Dinner" in medians.index and "Lunch" in medians.index:
        ax.set_title(
            f"Dinner tips run higher: median ${medians['Dinner']:.2f} "
            f"vs ${medians['Lunch']:.2f} at lunch"
        )
    else:
        ax.set_title("Tip amounts by meal time")
    ax.set_xlabel("Meal time")
    ax.set_ylabel("Tip (USD)")
    ax.set_ylim(0, None)


def plot_tip_boxplot(frame: pd.DataFrame) -> Figure:
    """Compare tip amounts across lunch and dinner."""
    tips = prepare_tips(frame)
    _configure_plot_style()
    fig, ax = plt.subplots(figsize=(9, 6))
    _draw_tip_boxplot(ax, tips)
    fig.tight_layout()
    return fig


def _draw_tip_percentage_by_day(ax: Axes, tips: pd.DataFrame) -> None:
    by_day = (
        tips.groupby("day", observed=True)["tip_pct"]
        .agg(["mean", "count"])
        .reindex(DAY_ORDER)
        .dropna(subset=["mean"])
    )
    if by_day.empty:
        raise ValueError("No rows have a supported day value.")

    bars = ax.bar(by_day.index, by_day["mean"], color=NEUTRAL, width=0.6)
    ax.bar_label(bars, fmt="%.1f%%", padding=4)
    ax.set_xticks(range(len(by_day)))
    ax.set_xticklabels(
        [f"{day}\n(n={count})" for day, count in zip(by_day.index, by_day["count"])]
    )
    best, worst = by_day["mean"].idxmax(), by_day["mean"].idxmin()
    ax.set_title(
        f"Tip % barely changes by day: {by_day['mean'].min():.1f}% ({worst}) "
        f"to {by_day['mean'].max():.1f}% ({best})"
    )
    ax.set_xlabel("Day of week (n = number of meals)")
    ax.set_ylabel("Average tip (% of bill)")
    ax.set_ylim(0, 20)


def plot_tip_percentage_by_day(frame: pd.DataFrame) -> Figure:
    """Plot average tip percentage by day with sample counts."""
    tips = prepare_tips(frame)
    _configure_plot_style()
    fig, ax = plt.subplots(figsize=(9, 6))
    _draw_tip_percentage_by_day(ax, tips)
    fig.tight_layout()
    return fig


def _draw_bill_vs_tip(ax: Axes, tips: pd.DataFrame) -> None:
    correlation = tips["total_bill"].corr(tips["tip"])
    sns.scatterplot(
        data=tips,
        x="total_bill",
        y="tip",
        hue="time",
        hue_order=MEAL_ORDER,
        palette=MEAL_COLORS,
        s=60,
        alpha=0.85,
        edgecolor="white",
        linewidth=0.8,
        ax=ax,
    )
    x = np.array([0, 55])
    ax.plot(x, 0.15 * x, ls="--", color=NEUTRAL, lw=1.2, label="15% tip line")
    ax.set_title(f"Bigger bills bring bigger tips (r = {correlation:.2f})")
    ax.set_xlabel("Total bill (USD)")
    ax.set_ylabel("Tip (USD)")
    ax.set_xlim(0, 55)
    ax.set_ylim(0, 11)
    ax.legend(title="Meal", loc="upper left")


def plot_bill_vs_tip(frame: pd.DataFrame) -> Figure:
    """Plot bill and tip amounts, including a reference 15% tip line."""
    tips = prepare_tips(frame)
    _configure_plot_style()
    fig, ax = plt.subplots(figsize=(10, 6))
    _draw_bill_vs_tip(ax, tips)
    fig.tight_layout()
    return fig


def _draw_correlation_heatmap(ax: Axes, tips: pd.DataFrame) -> None:
    corr = tips[["total_bill", "tip", "size"]].corr()
    labels = ["Total bill (USD)", "Tip (USD)", "Party size (people)"]
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        vmin=-1,
        vmax=1,
        center=0,
        cmap="PuOr",
        square=True,
        linewidths=2,
        linecolor="white",
        cbar_kws={"label": "Correlation (r)"},
        xticklabels=labels,
        yticklabels=labels,
        annot_kws={"size": 13},
        ax=ax,
    )
    ax.set_title(
        "Bill and tip move together most "
        f"(r = {corr.loc['total_bill', 'tip']:.2f})"
    )
    ax.tick_params(axis="x", rotation=0)
    ax.tick_params(axis="y", rotation=0)


def plot_correlation_heatmap(frame: pd.DataFrame) -> Figure:
    """Plot correlations among bill amount, tip amount, and party size."""
    tips = prepare_tips(frame)
    _configure_plot_style()
    fig, ax = plt.subplots(figsize=(9, 7))
    _draw_correlation_heatmap(ax, tips)
    fig.tight_layout()
    return fig


def plot_dashboard(frame: pd.DataFrame) -> Figure:
    """Compose the four main charts into one dashboard figure."""
    tips = prepare_tips(frame)
    _configure_plot_style()
    fig, axes = plt.subplots(2, 2, figsize=(16, 11))
    _draw_bill_histogram(axes[0, 0], tips)
    _draw_tip_boxplot(axes[0, 1], tips)
    _draw_tip_percentage_by_day(axes[1, 0], tips)
    _draw_bill_vs_tip(axes[1, 1], tips)

    for ax in axes.flat:
        ax.title.set_fontsize(12.5)
    fig.suptitle(
        "Restaurant tips: bills cluster at $10-$25, dinner tips higher, "
        f"tip % averages {tips['tip_pct'].mean():.1f}%",
        fontsize=16,
        fontweight="bold",
    )
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    return fig
