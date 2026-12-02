"""Dataset loading helpers."""

import pandas as pd
import seaborn as sns

REQUIRED_COLUMNS = ("total_bill", "tip", "sex", "smoker", "day", "time", "size")
NUMERIC_COLUMNS = ("total_bill", "tip", "size")


def load_tips() -> pd.DataFrame:
    """Load and prepare Seaborn's sample tips dataset."""
    return prepare_tips(sns.load_dataset("tips"))


def validate_tips(frame: pd.DataFrame) -> None:
    """Raise ``ValueError`` when a tips table is missing or has invalid data."""
    missing_columns = sorted(set(REQUIRED_COLUMNS) - set(frame.columns))
    if missing_columns:
        raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")
    if frame.empty:
        raise ValueError("The tips dataset must contain at least one row.")
    if frame.loc[:, list(REQUIRED_COLUMNS)].isna().any().any():
        raise ValueError("The tips dataset must not contain missing values.")

    for column in NUMERIC_COLUMNS:
        if not pd.api.types.is_numeric_dtype(frame[column]):
            raise ValueError(f"Column '{column}' must contain numeric values.")

    if (frame["total_bill"] <= 0).any():
        raise ValueError("Every total_bill value must be greater than zero.")
    if (frame["tip"] < 0).any():
        raise ValueError("Tip values must not be negative.")
    if (frame["size"] < 1).any():
        raise ValueError("Party size must be at least one.")


def prepare_tips(frame: pd.DataFrame) -> pd.DataFrame:
    """Validate a tips table and return a copy with tip percentage added."""
    validate_tips(frame)
    prepared = frame.copy()
    prepared["tip_pct"] = prepared["tip"].div(prepared["total_bill"]).mul(100)
    return prepared
