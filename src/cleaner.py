import pandas as pd


TITLE_CASE_COLUMNS = {"name", "city"}
NUMERIC_COLUMNS = ("Age", "Salary")
CITY_ALIASES = {"Mysore": "Mysuru"}


def is_id_column(column):
    name = str(column)
    return name.lower() == "id" or name.endswith(("ID", "Id", "_id"))


def clean_dataset(df):
    cleaned_df = df.copy()


    rows_before = len(cleaned_df)
    missing_before = int(cleaned_df.isnull().sum().sum())
    invalid_replaced = 0

    # Remove unnecessary whitespace from text columns
    text_columns = cleaned_df.select_dtypes(
        include=["object", "string"]
    ).columns

    for column in text_columns:
        cleaned_df[column] = cleaned_df[column].apply(
            lambda value: value.strip() if isinstance(value, str) else value
        )

        cleaned_df[column] = cleaned_df[column].replace(
            r"^\s*$", pd.NA, regex=True

        )

        if str(column).lower() in TITLE_CASE_COLUMNS:
            cleaned_df[column] = cleaned_df[column].apply(
                lambda value: value.title() if isinstance(value, str) else value
            )

        if str(column).lower() == "city":
            cleaned_df[column] = cleaned_df[column].replace(CITY_ALIASES)

    # Text such as "twenty" in a numeric column is treated as missing
    for column in NUMERIC_COLUMNS:
        if column in cleaned_df.columns:
            converted = pd.to_numeric(cleaned_df[column], errors="coerce")
            invalid_replaced += int(
                (converted.isna() & cleaned_df[column].notna()).sum()

            )
            cleaned_df[column] = converted

          # Remove duplicates before filling, so they do not skew median and mode
    duplicates_removed = int(cleaned_df.duplicated().sum())
    cleaned_df = cleaned_df.drop_duplicates().reset_index(drop=True)

    # Mark the values that are about to be filled
    for column in list(cleaned_df.columns):
        if cleaned_df[column].isnull().any() and not is_id_column(column):
            cleaned_df[f"{column}_was_filled"] = cleaned_df[column].isnull()

    # Fill missing numeric values with median
    numeric_columns = cleaned_df.select_dtypes(include="number").columns

    for column in numeric_columns:
        # Never invent IDs
        if is_id_column(column):
            values = cleaned_df[column].dropna()
            if (values % 1 == 0).all():
                cleaned_df[column] = cleaned_df[column].astype("Int64")

            continue

        if cleaned_df[column].isnull().any():
            median_value = cleaned_df[column].median()
            cleaned_df[column] = cleaned_df[column].fillna(median_value)

    # Fill missing text values
    for column in text_columns:
        # Converted numeric columns are already handled
        if column in NUMERIC_COLUMNS or is_id_column(column):
            continue

        if cleaned_df[column].isnull().any():
            if str(column).lower() == "name":
                cleaned_df[column] = cleaned_df[column].fillna("Unknown")
                continue


            mode_value = cleaned_df[column].mode()

            if not mode_value.empty:
                cleaned_df[column] = cleaned_df[column].fillna(
                    mode_value.iloc[0]
                )
            else:
                cleaned_df[column] = cleaned_df[column].fillna("Unknown")

    stats = {
        "rows_before": rows_before,
        "rows_after": len(cleaned_df),
        "missing_before": missing_before,
        "missing_after": int(cleaned_df.isnull().sum().sum()),
        "duplicates_removed": duplicates_removed,

        "invalid_values_replaced": invalid_replaced,
        "rows_removed": rows_before - len(cleaned_df)
    }

    return cleaned_df, stats