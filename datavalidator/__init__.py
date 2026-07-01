"""
datavalidator
-------------
A lightweight Python library to validate datasets before EDA.

Exposes a single high-level `DataValidator` class that runs all checks
(missing values, data type consistency, duplicates, outliers) and
produces a combined summary report.
"""

from typing import Dict, List, Optional
import pandas as pd

from .validation.missing import check_missing_values, has_missing_values
from .validation.datatype import check_data_types, find_mixed_type_columns
from .quality.duplicates import check_duplicates, drop_duplicates
from .quality.outliers import check_outliers_iqr, get_outlier_rows

__version__ = "0.1.0"

__all__ = [
    "DataValidator",
    "check_missing_values",
    "has_missing_values",
    "check_data_types",
    "find_mixed_type_columns",
    "check_duplicates",
    "drop_duplicates",
    "check_outliers_iqr",
    "get_outlier_rows",
]


class DataValidator:
    """
    High-level entry point that runs every check in the library
    against a DataFrame and returns a single combined report.

    Example
    -------
    >>> import pandas as pd
    >>> from datavalidator import DataValidator
    >>> df = pd.read_csv("my_data.csv")
    >>> dv = DataValidator(df)
    >>> report = dv.run_all()
    >>> dv.print_summary()
    """

    def __init__(self, df: pd.DataFrame, expected_types: Optional[Dict[str, str]] = None):
        self.df = df
        self.expected_types = expected_types
        self._report: Dict[str, object] = {}

    def run_all(self, duplicate_subset: Optional[List[str]] = None,
                outlier_columns: Optional[List[str]] = None) -> Dict[str, object]:
        """Run all validation and quality checks and store the results."""
        self._report = {
            "missing_values": check_missing_values(self.df),
            "data_types": check_data_types(self.df, self.expected_types),
            "mixed_type_columns": find_mixed_type_columns(self.df),
            "duplicates": check_duplicates(self.df, subset=duplicate_subset),
            "outliers": check_outliers_iqr(self.df, columns=outlier_columns),
        }
        return self._report

    def print_summary(self) -> None:
        """Print a human-readable summary of the last run report."""
        if not self._report:
            self.run_all()

        rows, cols = self.df.shape
        print("=" * 50)
        print("DATA VALIDATION SUMMARY")
        print("=" * 50)
        print(f"Dataset shape: {rows} rows x {cols} columns\n")

        missing = self._report["missing_values"]
        flagged_missing = missing[missing["missing_count"] > 0]
        print(f"Missing values: {len(flagged_missing)} column(s) affected")
        if not flagged_missing.empty:
            print(flagged_missing.to_string(index=False))
        print()

        mixed = self._report["mixed_type_columns"]
        print(f"Mixed-type columns: {len(mixed)}")
        if mixed:
            print(f"  -> {mixed}")
        print()

        dup = self._report["duplicates"]
        print(f"Duplicate rows: {dup['duplicate_count']} ({dup['duplicate_percent']}%)")
        print()

        outliers = self._report["outliers"]
        flagged_outliers = outliers[outliers["outlier_count"] > 0] if not outliers.empty else outliers
        print(f"Outliers (IQR method): {len(flagged_outliers)} column(s) affected")
        if not flagged_outliers.empty:
            print(flagged_outliers[["column", "outlier_count", "outlier_percent"]].to_string(index=False))
        print("=" * 50)

    @property
    def report(self) -> Dict[str, object]:
        """Return the last generated report (runs all checks if not already run)."""
        if not self._report:
            self.run_all()
        return self._report
