# CSV Data Cleaning and ETL Automation Tool

A menu-driven Python tool that profiles, cleans, validates and exports CSV data.

## Features

- View dataset summaries, missing values and duplicate records
- Clean and validate data
- Export the cleaned dataset as CSV
- Generate a JSON quality report and charts


## Command Promp

python --version

python -m pip --version

mkdir DataCleaningETL
cd DataCleaningETL

python -m venv venv

venv\Scripts\activate

python -m pip install pandas numpy matplotlib seaborn openpyxl

pip freeze > requirements.txt

python src/main.py

python pandas etl data-cleaning matplotlib cli data-analysis

python -m unittest discover tests









## Sample results

| Measure | Before | After |
|---|---|---|
| Rows | 1000 | 980 |
| Missing values | 192 | 0 |
| Duplicate rows | 20 | 0 |

## Tech stack

Python, pandas, Matplotlib, unittest

## Setup

```
pip install -r requirements.txt
python src/main.py
```

In the menu, choose 1 to import (press Enter for the sample data),
5 to clean, 7 to export and 8 to generate the report and charts.

## Cleaning rules

- Trim spaces, capitalise `Name` and `City`, and treat `Mysore` as `Mysuru`
- Treat non-numeric `Age` and `Salary` values as missing
- Remove duplicate rows
- Fill missing numbers with the median, names with `Unknown` and other text with the most common value
- Never fill missing IDs

## Tests

```
python -m unittest discover tests
```

## Advantages

- Removes duplicates and handles missing values in a few steps
- Simple menu-driven interface
- Modular code for loading, cleaning, validation, export and charts
- Keeps the raw data unchanged by default
- Marks filled values with `_was_filled` columns
- Generates a JSON quality report and charts

## Limitations

- Cleaning rules are tied to specific column names
- Supports only CSV files
- Requires manual menu selection
- Filled values are estimates or placeholders and may affect analysis
- Out-of-range values, such as an age of 150, are flagged but not corrected
- Loads the whole file into memory, so very large files may be a problem

## Future Improvements

- Add command-line arguments for automated runs
- Move cleaning rules into a config file
- Support Excel input
- Load cleaned data into a SQLite database

IF the data is uncleaned
<img width="888" height="971" alt="image" src="https://github.com/user-attachments/assets/6ab7ca5d-9a03-45c3-a798-0ceaccc19368" />

<img width="851" height="485" alt="image" src="https://github.com/user-attachments/assets/03433579-36ff-4422-bb85-e18361f47556" />

After cleaning 
<img width="1065" height="737" alt="image" src="https://github.com/user-attachments/assets/c8b757d6-1b0a-4f55-8e43-389a75edb10b" />
