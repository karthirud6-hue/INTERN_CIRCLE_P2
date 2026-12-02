import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pytest

from tips_visualization.exports import CHARTS, export_figures
from tips_visualization.plots import plot_dashboard


@pytest.mark.parametrize("plotter", CHARTS.values())
def test_each_chart_returns_a_figure(plotter, sample_tips):
    figure = plotter(sample_tips)
    try:
        assert figure.axes
    finally:
        plt.close(figure)


def test_dashboard_contains_four_charts(sample_tips):
    figure = plot_dashboard(sample_tips)
    try:
        assert len(figure.axes) == 4
    finally:
        plt.close(figure)


def test_export_figures_writes_all_pngs(sample_tips, tmp_path):
    saved = export_figures(sample_tips, tmp_path / "charts")

    assert set(saved) == set(CHARTS)
    assert all(path.is_file() and path.stat().st_size > 0 for path in saved.values())
