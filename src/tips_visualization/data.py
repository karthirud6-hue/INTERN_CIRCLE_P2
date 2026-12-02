"""Dataset loading helpers."""

import pandas as pd
import seaborn as sns


def load_tips() -> pd.DataFrame:
    """Load Seaborn's sample tips dataset."""
    return sns.load_dataset("tips")
