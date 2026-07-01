"""
outliers.py
-----------
Detects outliers in numeric columns using the Interquartile Range (IQR)
method: values below Q1 - 1.5*IQR or above Q3 + 1.5*IQR are flagged.
"""

from typing import List, Optional
import pandas as pd


def check_outliers_iqr(df: pd.DataFrame, columns: Optional[List[str]] = None) -> pd.DataFrame:
    """
    Detect outliers in numeric columns using the IQR method.

    Parameters
    ----------
    df : pd.DataFrame
        The dataset to validate.
    columns : list of str, optional
        Specific numeric columns to check. If None, all numeric
        columns in the DataFrame are checked.

    Returns
    -------
    pd.DataFrame
        A DataFrame with columns:
            - 'column'          : column name
            - 'q1', 'q3', 'iqr' : quartile stats used for the bounds
            - 'lower_bound'     : Q1 - 1.5 * IQR
            - 'upper_bound'     : Q3 + 1.5 * IQR
            - 'outlier_count'   : number of values outside the bounds
            - 'outlier_percent' : percentage of rows flagged as outliers
    """
    if df is None or df.empty:
        return pd.DataFrame(columns=[
            "column", "q1", "q3", "iqr", "lower_bound",
            "upper_bound", "outlier_count", "outlier_percent"
        ])

    target_columns = columns if columns is not None else df.select_dtypes(include="number").columns.tolist()
    total_rows = len(df)
    rows = []

    for col in target_columns:
        series = df[col].dropna()
        if series.empty:
            continue

        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        outlier_mask = (series < lower_bound) | (series > upper_bound)
        outlier_count = int(outlier_mask.sum())
        outlier_percent = round((outlier_count / total_rows) * 100, 2)

        rows.append({
            "column": col,
            "q1": q1,
            "q3": q3,
            "iqr": iqr,
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
            "outlier_count": outlier_count,
            "outlier_percent": outlier_percent,
        })

    return pd.DataFrame(rows)


def get_outlier_rows(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Return the actual rows flagged as outliers for a single numeric column."""
    series = df[column].dropna()
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    return df[(df[column] < lower_bound) | (df[column] > upper_bound)]
