from pathlib import Path
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def create_quality_pie_chart(df, output_directory):
    output_directory = Path(output_directory)
    output_directory.mkdir(parents=True, exist_ok=True)

    # Calculate present and missing values
    total_cells = df.size
    missing_cells = int(df.isnull().sum().sum())
    present_cells = total_cells - missing_cells

    # Pie chart: Dataset completeness
    plt.figure(figsize=(7, 7))

    values = [present_cells, missing_cells]
    labels = ["Present Values", "Missing Values"]

    # A zero-size slice makes the labels overlap
    if missing_cells == 0:
        values, labels = values[:1], labels[:1]

    plt.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)

    plt.title("Dataset Data Quality")
    plt.savefig(
        output_directory / "dataset_completeness.png",
        bbox_inches="tight"
    )
    plt.close()

    # Bar chart: Missing values per column
    missing_by_column = df.isnull().sum()

    plt.figure(figsize=(9, 5))

    missing_by_column.plot(kind="bar")

    plt.title("Missing Values by Column")
    plt.xlabel("Columns")
    plt.ylabel("Number of Missing Values")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(
        output_directory / "missing_values_by_column.png",
        bbox_inches="tight"
    )
    plt.close()

    print("\n========== VISUAL REPORT ==========")
    print("Charts generated successfully!")
    print(f"1. {output_directory / 'dataset_completeness.png'}")
    print(f"2. {output_directory / 'missing_values_by_column.png'}")