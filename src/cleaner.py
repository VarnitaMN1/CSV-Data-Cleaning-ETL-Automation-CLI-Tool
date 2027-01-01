import pandas as pd


def clean_dataset(df):
    cleaned_df = df.copy()

    rows_before = len(cleaned_df)
    missing_before = int(cleaned_df.isnull().sum().sum())
    duplicates_before = int(cleaned_df.duplicated().sum())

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

        cleaned_df[column] = cleaned_df[column].apply(
            lambda value: value.title() if isinstance(value, str) else value
        )

    # Fill missing numeric values with median
    numeric_columns = cleaned_df.select_dtypes(
        include="number"
    ).columns

    for column in numeric_columns:
        if cleaned_df[column].isnull().any():
            median_value = cleaned_df[column].median()
            cleaned_df[column] = cleaned_df[column].fillna(median_value)

    # Fill missing text values with mode
    for column in text_columns:
        if cleaned_df[column].isnull().any():
            mode_value = cleaned_df[column].mode()

            if not mode_value.empty:
                cleaned_df[column] = cleaned_df[column].fillna(
                    mode_value.iloc[0]
                )
            else:
                cleaned_df[column] = cleaned_df[column].fillna("Unknown")

    # Remove duplicate records
    cleaned_df = cleaned_df.drop_duplicates().reset_index(drop=True)

    stats = {
        "rows_before": rows_before,
        "rows_after": len(cleaned_df),
        "missing_before": missing_before,
        "missing_after": int(cleaned_df.isnull().sum().sum()),
        "duplicates_removed": duplicates_before,
        "rows_removed": rows_before - len(cleaned_df)
    }

    return cleaned_df, stats