import json
from pathlib import Path
from datetime import datetime


def export_dataset(df, output_path):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(path, index=False)

    print(f"\nCleaned dataset exported successfully!")
    print(f"Location: {path}")


def export_quality_report(
    df,
    output_path,
    cleaning_stats=None,
    validation_issues=None
):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    report = {
        "generated_at": datetime.now().isoformat(),
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "column_names": list(df.columns),
        "missing_values": {
            column: int(count)
            for column, count in df.isnull().sum().items()
        },
        "total_missing_values": int(df.isnull().sum().sum()),
        "duplicate_records": int(df.duplicated().sum()),
        "data_types": {
            column: str(dtype)
            for column, dtype in df.dtypes.items()
        },
        "cleaning_statistics": cleaning_stats or {},
        "validation_issues": validation_issues or []
    }

    with open(path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, default=str)

    print(f"\nData quality report generated!")
    print(f"Location: {path}")