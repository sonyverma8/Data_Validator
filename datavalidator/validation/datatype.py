"""
datatype.py
-----------
Checks data type consistency for each column in a DataFrame, and
optionally flags mismatches against an expected schema.
"""

from typing import Dict, Optional
import pandas as pd


def check_data_types(df: pd.DataFrame, expected_types: Optional[Dict[str, str]] = None) -> pd.DataFrame:
    """
    Inspect the data type of each column and optionally compare it
    against an expected schema.

    Parameters
    ----------
    df : pd.DataFrame
        The dataset to validate.
    expected_types : dict, optional
        Mapping of column_name -> expected dtype string (e.g. {"age": "int64"}).
        If provided, a 'matches_expected' column is added to the output.

    Returns
    -------
    pd.DataFrame
        A DataFrame with columns:
            - 'column'            : column name
            - 'detected_dtype'    : dtype pandas inferred
            - 'expected_dtype'    : expected dtype (if provided, else None)
            - 'matches_expected'  : bool (only meaningful if expected_types given)
    """
    if df is None or df.empty:
        return pd.DataFrame(columns=["column", "detected_dtype", "expected_dtype", "matches_expected"])

    rows = []
    for col in df.columns:
        detected = str(df[col].dtype)
        expected = expected_types.get(col) if expected_types else None
        matches = (detected == expected) if expected is not None else None
        rows.append({
            "column": col,
            "detected_dtype": detected,
            "expected_dtype": expected,
            "matches_expected": matches,
        })

    return pd.DataFrame(rows)


def find_mixed_type_columns(df: pd.DataFrame) -> list:
    """
    Detect object-dtype columns that actually contain a mix of Python
    types (e.g. strings and numbers mixed together), which often signals
    a data quality issue.

    Returns
    -------
    list of str
        Column names that contain more than one underlying Python type.
    """
    mixed_columns = []
    if df is None or df.empty:
        return mixed_columns

    for col in df.select_dtypes(include="object").columns:
        types_in_column = df[col].dropna().map(type).unique()
        if len(types_in_column) > 1:
            mixed_columns.append(col)

    return mixed_columns
