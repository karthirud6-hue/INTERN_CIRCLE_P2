import pytest

from tips_visualization.analysis import summarize_tips


def test_summarize_tips_returns_expected_metrics(sample_tips):
    summary = summarize_tips(sample_tips)

    assert summary["meals"] == 4
    assert summary["median_bill"] == 25.0
    assert summary["mean_tip_pct"] == pytest.approx(15.0)
    assert summary["median_tip_pct"] == pytest.approx(15.0)
    assert -1 <= summary["bill_tip_correlation"] <= 1
