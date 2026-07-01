"""
main.py
-------
Demo / CLI entry point for the DataValidator library.

Usage
-----
    python main.py                  # runs on built-in sample data
    python main.py path/to/file.csv # runs validation on your own CSV
"""

import sys
import pandas as pd

from datavalidator import DataValidator


def load_sample_data() -> pd.DataFrame:
    """Create a small sample dataset with intentional data quality issues."""
    data = {
        "id": [1, 2, 3, 4, 5, 5, 7, 8],
        "age": [25, 30, None, 45, 29, 29, 22, 250],   # missing value + outlier
        "salary": [50000, 60000, 55000, None, 58000, 58000, 300000, 52000],  # missing + outlier
        "city": ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Mumbai", 123, "Pune"],  # mixed type
    }
    return pd.DataFrame(data)


def main() -> None:
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
        print(f"Loading dataset from: {csv_path}")
        df = pd.read_csv(csv_path)
    else:
        print("No file provided — running on built-in sample data.")
        df = load_sample_data()

    validator = DataValidator(df)
    validator.run_all()
    validator.print_summary()


if __name__ == "__main__":
    main()
