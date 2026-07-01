"""
missing.py
-----------
Checks for missing values in a pandas DataFrame, reporting both the
raw count and the percentage of missing values per column.
"""

import pandas as pd


def check_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute the number and percentage of missing values for each column.

    Parameters
    ----------
    df : pd.DataFrame
        The dataset to validate.

    Returns
    -------
    pd.DataFrame
        A DataFrame with columns:
            - 'column'            : column name
            - 'missing_count'     : number of missing (NaN/None) values
            - 'missing_percent'   : percentage of missing values (0-100)
        Sorted in descending order of missing_percent.
    """
    if df is None or df.empty:
        return pd.DataFrame(columns=["column", "missing_count", "missing_percent"])

    total_rows = len(df)
    missing_count = df.isnull().sum()
    missing_percent = (missing_count / total_rows * 100).round(2)

    result = pd.DataFrame({
        "column": missing_count.index,
        "missing_count": missing_count.values,
        "missing_percent": missing_percent.values,
    }).reset_index(drop=True)

    result = result.sort_values(by="missing_percent", ascending=False).reset_index(drop=True)
    return result


def has_missing_values(df: pd.DataFrame) -> bool:
    """Quick boolean check: does the DataFrame contain any missing values?"""
    return bool(df.isnull().values.any()) if df is not None and not df.empty else False
