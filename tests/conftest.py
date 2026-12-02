import pandas as pd
import pytest


@pytest.fixture
def sample_tips() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "total_bill": [10.0, 20.0, 30.0, 40.0],
            "tip": [1.0, 4.0, 3.0, 8.0],
            "sex": ["Female", "Male", "Female", "Male"],
            "smoker": ["No", "Yes", "No", "Yes"],
            "day": ["Thur", "Fri", "Sat", "Sun"],
            "time": ["Lunch", "Dinner", "Lunch", "Dinner"],
            "size": [2, 3, 2, 4],
        }
    )
