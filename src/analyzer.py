def dataset_summary(df):
    print("\n========== DATASET SUMMARY ==========")
    print(f"Total Rows       : {df.shape[0]}")
    print(f"Total Columns    : {df.shape[1]}")
    print(f"Total Missing    : {df.isnull().sum().sum()}")
    print(f"Duplicate Rows   : {df.duplicated().sum()}")

    print("\nColumn Names:")
    print(list(df.columns))

    print("\nData Types:")
    print(df.dtypes)

    print("\nStatistical Summary:")
    print(df.describe(include="all").transpose())


def missing_value_summary(df):
    print("\n========== MISSING VALUES ==========")

    missing = df.isnull().sum()
    missing = missing[missing > 0]

    if missing.empty:
        print("No missing values found.")
    else:
        print(missing)
        print(f"\nTotal Missing Values: {missing.sum()}")


def duplicate_summary(df):
    print("\n========== DUPLICATE RECORDS ==========")

    duplicates = df[df.duplicated()]

    print(f"Total Duplicate Records: {len(duplicates)}")

    if duplicates.empty:
        print("No duplicate records found.")
    else:
        print("\nFirst 10 Duplicate Records:")
        print(duplicates.head(10))