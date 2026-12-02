import pandas as pd
import pytest

import tips_visualization.data as data_module
from tips_visualization.data import prepare_tips, validate_tips


def test_prepare_tips_adds_percentage_without_mutating_input(sample_tips):
    prepared = prepare_tips(sample_tips)

    assert prepared["tip_pct"].tolist() == [10.0, 20.0, 10.0, 20.0]
    assert "tip_pct" not in sample_tips.columns


def test_validate_tips_reports_missing_columns(sample_tips):
    with pytest.raises(ValueError, match="Missing required columns: day"):
        validate_tips(sample_tips.drop(columns="day"))


@pytest.mark.parametrize(
    ("column", "value", "message"),
    [
        ("total_bill", 0.0, "total_bill value must be greater than zero"),
        ("tip", -1.0, "Tip values must not be negative"),
        ("size", 0, "Party size must be at least one"),
    ],
)
def test_validate_tips_rejects_invalid_numeric_values(sample_tips, column, value, message):
    invalid = sample_tips.copy()
    invalid.loc[0, column] = value

    with pytest.raises(ValueError, match=message):
        validate_tips(invalid)


def test_validate_tips_rejects_missing_values(sample_tips):
    invalid = sample_tips.copy()
    invalid.loc[0, "time"] = pd.NA

    with pytest.raises(ValueError, match="must not contain missing values"):
        validate_tips(invalid)


def test_load_tips_prepares_the_loaded_dataset(monkeypatch, sample_tips):
    monkeypatch.setattr(data_module.sns, "load_dataset", lambda name: sample_tips)

    loaded = data_module.load_tips()

    assert loaded["tip_pct"].tolist() == [10.0, 20.0, 10.0, 20.0]
