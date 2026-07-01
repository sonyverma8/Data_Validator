# DataValidator

A lightweight Python library to validate datasets **before** diving into EDA — because clean analysis starts with clean data.

## 🔍 What it checks

- ✅ Missing values + missing percentage per column
- ✅ Data type consistency (including mixed-type column detection)
- ✅ Duplicate rows
- ✅ Outliers using the IQR method

The goal is simple: catch data quality issues early, instead of discovering them halfway through an analysis.

## 🛠️ Tech Stack

- Python
- Pandas

## 📁 Project Structure

```
Data_Validator/
│
├── main.py
├── setup.py
├── requirements.txt
├── README.md
│
└── datavalidator/
    ├── validation/
    │   ├── missing.py
    │   └── datatype.py
    │
    └── quality/
        ├── duplicates.py
        └── outliers.py
```

The project follows a modular, package-style design with separate `validation` and `quality` sub-packages, making it easy to extend with new checks down the line.

## 📦 Installation

Clone the repo and install locally:

```bash
git clone https://github.com/sonyverma8/Data_Validator.git
cd Data_Validator
pip install -r requirements.txt
pip install -e .
```

## 🚀 Usage

### Quick start with the demo script

```bash
python main.py                     # runs on built-in sample data
python main.py path/to/data.csv    # runs validation on your own CSV
```

### Using it as a library

```python
import pandas as pd
from datavalidator import DataValidator

df = pd.read_csv("my_data.csv")

validator = DataValidator(df)
report = validator.run_all()
validator.print_summary()
```

### Running individual checks

```python
from datavalidator import (
    check_missing_values,
    check_data_types,
    check_duplicates,
    check_outliers_iqr,
)

check_missing_values(df)
check_data_types(df, expected_types={"age": "int64"})
check_duplicates(df)
check_outliers_iqr(df)
```

## 📊 Example Output

```
==================================================
DATA VALIDATION SUMMARY
==================================================
Dataset shape: 8 rows x 4 columns

Missing values: 2 column(s) affected
 column  missing_count  missing_percent
    age              1            12.50
 salary              1            12.50

Mixed-type columns: 1
  -> ['city']

Duplicate rows: 1 (12.5%)

Outliers (IQR method): 2 column(s) affected
 column  outlier_count  outlier_percent
    age              1            12.50
 salary              1            12.50
==================================================
```

## 🧩 Extending the library

New checks can be added as standalone functions inside `validation/` (schema-level checks) or `quality/` (data quality checks), then re-exported from the relevant `__init__.py`. The `DataValidator` class can be updated to call the new check inside `run_all()`.

## 📄 License

MIT

## ✍️ Author

**Sony Verma**
[LinkedIn](https://linkedin.com/in/sony-verma) • [GitHub](https://github.com/sonyverma8)
