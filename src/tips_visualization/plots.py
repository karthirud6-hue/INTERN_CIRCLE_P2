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
