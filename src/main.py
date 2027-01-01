from pathlib import Path
import sys

# Add src folder to Python import path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from loader import load_dataset
from analyzer import (
    dataset_summary,
    missing_value_summary,
    duplicate_summary
)
from cleaner import clean_dataset
from validator import validate_dataset, print_validation
from exporter import export_dataset, export_quality_report
from visualizer import create_quality_pie_chart


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DEFAULT_FILE = PROJECT_ROOT / "data" / "raw" / "customers_1000.csv"

CLEANED_FILE = PROJECT_ROOT / "data" / "cleaned" / "customers_cleaned.csv"

REPORT_FILE = PROJECT_ROOT / "reports" / "data_quality_report.json"

CHART_DIRECTORY = PROJECT_ROOT / "reports" / "charts"


def display_menu():
    print("\n======================================")
    print("     AUTOMATED DATA CLEANING & ETL")
    print("======================================")
    print("1. Import CSV Dataset")
    print("2. View Dataset Summary")
    print("3. Detect Missing Values")
    print("4. Detect Duplicate Records")
    print("5. Clean Dataset")
    print("6. Validate Dataset")
    print("7. Export Cleaned Dataset")
    print("8. Generate Data Quality Report & Charts")
    print("9. Exit")
    print("======================================")


def main():
    df = None
    cleaned_df = None
    cleaning_stats = None

    while True:
        display_menu()

        try:
            choice = input("Enter your choice (1-9): ").strip()

            if choice == "1":
                file_input = input(
                    "Enter CSV path (press Enter for default dataset): "
                ).strip()

                file_path = (
                    Path(file_input)
                    if file_input
                    else DEFAULT_FILE
                )

                if not file_path.is_absolute():
                    file_path = PROJECT_ROOT / file_path

                try:
                    df = load_dataset(file_path)
                    cleaned_df = None
                    cleaning_stats = None

                    print("\nDataset imported successfully!")
                    print(f"File: {file_path}")
                    print(f"Total Records: {len(df)}")

                except (FileNotFoundError, ValueError) as error:
                    print(f"\nImport Error: {error}")
                except Exception as error:
                    print(f"\nCould not import dataset: {error}")

            elif choice in ["2", "3", "4", "5", "6", "7", "8"]:

                if df is None:
                    print("\nPlease import a dataset first using option 1.")
                    continue

                if choice == "2":
                    dataset_summary(df)

                elif choice == "3":
                    missing_value_summary(df)

                elif choice == "4":
                    duplicate_summary(df)

                elif choice == "5":
                    confirmation = input(
                        "\nAre you sure you want to clean the dataset? (y/n): "
                    ).strip().lower()

                    if confirmation == "y":
                        cleaned_df, cleaning_stats = clean_dataset(df)

                        print("\nDataset cleaned successfully!")
                        print("\nCleaning Statistics:")

                        for key, value in cleaning_stats.items():
                            print(f"{key.replace('_', ' ').title()}: {value}")

                    else:
                        print("\nCleaning cancelled.")

                elif choice == "6":
                    target_df = cleaned_df if cleaned_df is not None else df

                    issues = validate_dataset(target_df)
                    print_validation(issues)

                elif choice == "7":
                    if cleaned_df is None:
                        print("\nPlease clean the dataset first using option 5.")
                    else:
                        export_dataset(cleaned_df, CLEANED_FILE)

                elif choice == "8":
                    target_df = cleaned_df if cleaned_df is not None else df

                    issues = validate_dataset(target_df)

                    export_quality_report(
                        target_df,
                        REPORT_FILE,
                        cleaning_stats,
                        issues
                    )

                    create_quality_pie_chart(
                        target_df,
                        CHART_DIRECTORY
                    )

            elif choice == "9":
                print("\nThank you for using Automated Data Cleaning & ETL!")
                break

            else:
                print("\nInvalid choice! Please enter a number between 1 and 9.")

        except (KeyboardInterrupt, EOFError):
            print("\n\nApplication closed.")
            break

        except Exception as error:
            print(f"\nUnexpected Error: {error}")


if __name__ == "__main__":
    main()