def validate_dataset(df):
    issues = []

    if df.empty:
        issues.append("Dataset is empty.")

    missing = df.isnull().sum()

    for column, count in missing.items():
        if count > 0:
            issues.append(
                f"{column} contains {count} missing values."
            )

    duplicates = df.duplicated().sum()

    if duplicates > 0:
        issues.append(
            f"Dataset contains {duplicates} duplicate records."
        )

    if "Age" in df.columns:
        invalid_age = (
            (df["Age"] < 0) | (df["Age"] > 120)
        ).sum()

        if invalid_age > 0:
            issues.append(
                f"Age column contains {invalid_age} invalid values."
            )

    if "Salary" in df.columns:
        invalid_salary = (df["Salary"] < 0).sum()

        if invalid_salary > 0:
            issues.append(
                f"Salary column contains {invalid_salary} negative values."
            )

    return issues


def print_validation(issues):
    print("\n========== DATA VALIDATION ==========")

    if not issues:
        print("PASS: No data quality issues found.")
    else:
        print(f"Found {len(issues)} issue(s):")

        for number, issue in enumerate(issues, start=1):
            print(f"{number}. {issue}")