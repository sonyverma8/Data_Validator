"""
duplicates.py
-------------
Detects duplicate rows in a pandas DataFrame, either across the full
row or a specific subset of columns.
"""

from typing import List, Optional
import pandas as pd


def check_duplicates(df: pd.DataFrame, subset: Optional[List[str]] = None) -> dict:
    """
    Identify duplicate rows in the dataset.

    Parameters
    ----------
    df : pd.DataFrame
        The dataset to validate.
    subset : list of str, optional
        Columns to consider when identifying duplicates. If None,
        all columns are used.

    Returns
    -------
    dict
        {
            "duplicate_count": int,
            "duplicate_percent": float,
            "duplicate_indices": list[int]
        }
    """
    if df is None or df.empty:
        return {"duplicate_count": 0, "duplicate_percent": 0.0, "duplicate_indices": []}

    duplicate_mask = df.duplicated(subset=subset, keep="first")
    duplicate_count = int(duplicate_mask.sum())
    duplicate_percent = round((duplicate_count / len(df)) * 100, 2)
    duplicate_indices = df.index[duplicate_mask].tolist()

    return {
        "duplicate_count": duplicate_count,
        "duplicate_percent": duplicate_percent,
        "duplicate_indices": duplicate_indices,
    }


def drop_duplicates(df: pd.DataFrame, subset: Optional[List[str]] = None) -> pd.DataFrame:
    """Return a copy of the DataFrame with duplicate rows removed."""
    if df is None or df.empty:
        return df
    return df.drop_duplicates(subset=subset, keep="first").reset_index(drop=True)
