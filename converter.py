import pandas as pd
import argparse
import logging
import os

# Create logs folder
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/converter.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def clean_data(df):
    """Clean and normalize data"""

    original_rows = len(df)

    # Remove duplicates
    duplicates_removed = df.duplicated().sum()
    df = df.drop_duplicates()

    # Clean column names
    df.columns = [
        col.strip().lower().replace(" ", "_")
        for col in df.columns
    ]

    # Handle missing values
    for col in df.columns:

        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].mean())

        else:
            df[col] = df[col].fillna("Unknown")

    report = {
        "Original Rows": original_rows,
        "Final Rows": len(df),
        "Duplicates Removed": duplicates_removed
    }

    return df, report


def generate_missing_report(df):
    """Generate missing value report"""

    return pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum().values,
        "Missing Percentage": (
            (df.isnull().sum() / len(df)) * 100
        ).round(2).values
    })


def generate_summary(df):
    """Generate summary statistics"""

    try:
        return df.describe(include="all")
    except Exception:
        return pd.DataFrame()


def convert_csv_to_excel(input_file, output_file):

    try:

        logging.info(f"Reading file: {input_file}")

        df = pd.read_csv(input_file)

        missing_report = generate_missing_report(df)

        cleaned_df, cleaning_report = clean_data(df)

        summary_report = generate_summary(cleaned_df)

        with pd.ExcelWriter(
            output_file,
            engine="openpyxl"
        ) as writer:

            cleaned_df.to_excel(
                writer,
                sheet_name="Cleaned_Data",
                index=False
            )

            summary_report.to_excel(
                writer,
                sheet_name="Summary"
            )

            pd.DataFrame(
                cleaning_report.items(),
                columns=["Metric", "Value"]
            ).to_excel(
                writer,
                sheet_name="Cleaning_Report",
                index=False
            )

            missing_report.to_excel(
                writer,
                sheet_name="Missing_Value_Report",
                index=False
            )

        logging.info("Conversion successful")

        print("\n✅ CSV Successfully Converted!")
        print(f"📁 Output File: {output_file}")

    except FileNotFoundError:
        print("❌ Input file not found.")
        logging.error("Input file not found")

    except pd.errors.EmptyDataError:
        print("❌ CSV file is empty.")
        logging.error("CSV file is empty")

    except Exception as e:
        print(f"❌ Error: {e}")
        logging.error(str(e))


def main():

    parser = argparse.ArgumentParser(
        description="CSV to Excel Converter"
    )

    parser.add_argument(
        "-i",
        "--input",
        required=True,
        help="Input CSV file path"
    )

    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Output Excel file path"
    )

    args = parser.parse_args()

    convert_csv_to_excel(
        args.input,
        args.output
    )


if __name__ == "__main__":
    main()
