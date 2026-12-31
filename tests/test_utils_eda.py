"""tests/test_utils_eda.py - Tests for reusable EDA functions.

WHY: Professional Python projects include tests to verify that reusable
     functions work correctly and to catch problems early when changes
     are made.

OBS: You do not need to read or modify this file.
"""

# === DECLARE IMPORTS (BRING IN FREE CODE) ===

import logging

import pandas as pd
import pytest

from datafun.utils_eda import (
    build_data_dictionary,
    get_correlation,
    get_correlation_matrix,
    get_duplicate_count,
    get_grouped_numeric_summary,
    get_missing_counts,
    get_numeric_summary,
    inspect,
    make_analytical_view,
)

# === CONFIGURE A LOGGER FOR TESTS ===

LOG: logging.Logger = logging.getLogger("test_utils_eda")


# === DEFINE SMALL TEST DATA ===


@pytest.fixture
def df() -> pd.DataFrame:
    """Return a small dataset with one missing value and one duplicate row."""
    return pd.DataFrame(
        {
            "group": ["a", "a", "b", "b", "b"],
            "x": [1.0, 2.0, 3.0, 3.0, None],
            "y": [2.0, 4.0, 6.0, 6.0, 8.0],
        }
    )


# === TEST DESCRIBING THE DATA ===


def test_inspect(df: pd.DataFrame) -> None:
    """Confirm inspect reports the grain and shape."""
    text = inspect(df=df, grain="one observation", log=LOG)
    assert "one observation" in text
    assert "5 rows" in text
    assert "3 columns" in text


def test_data_quality_counts(df: pd.DataFrame) -> None:
    """Confirm missing values and duplicates are counted."""
    dictionary = build_data_dictionary(df=df, log=LOG).set_index("column")
    assert dictionary.loc["x", "missing_count"] == 1
    assert dictionary.loc["x", "missing_pct"] == 20.0
    assert get_missing_counts(df=df, log=LOG)["x"] == 1
    assert get_duplicate_count(df=df, log=LOG) == 1


def test_make_analytical_view(df: pd.DataFrame) -> None:
    """Confirm rows missing a required value are excluded."""
    view = make_analytical_view(df=df, required_columns=["x"], log=LOG)
    assert len(view) == 4
    assert len(df) == 5


# === TEST SUMMARIES ===


def test_numeric_summaries(df: pd.DataFrame) -> None:
    """Confirm overall and grouped summaries."""
    summary = get_numeric_summary(df=df, numeric_columns=["y"], log=LOG)
    assert summary.loc["y", "max"] == 8.0
    grouped = get_grouped_numeric_summary(
        df=df, numeric_columns=["y"], group_column="group", log=LOG
    )
    assert grouped.loc["a", ("y", "mean")] == 3.0


def test_correlation(df: pd.DataFrame) -> None:
    """Confirm correlation of two perfectly related columns."""
    assert get_correlation(df=df, x="x", y="y", log=LOG) == pytest.approx(1.0)
    matrix = get_correlation_matrix(df=df, numeric_columns=["x", "y"], log=LOG)
    assert matrix.shape == (2, 2)
