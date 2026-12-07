
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "raw"
OUTPUT_PATH = PROJECT_ROOT / "docs"

missing_profiles = []
duplicate_profiles = []

csv_files = sorted(DATA_PATH.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError(f"No CSV files found in {DATA_PATH}")

for file in csv_files:
    print(f"Profiling: {file.name}")

    df = pd.read_csv(file)

    # Missing values profile
    for column in df.columns:
        missing_count = int(df[column].isna().sum())

        missing_profiles.append({
            "table_name": file.stem,
            "column_name": column,
            "data_type": str(df[column].dtype),
            "missing_count": missing_count,
            "missing_percentage": round(
                missing_count / len(df) * 100, 2
            ) if len(df) else 0,
            "unique_values": int(df[column].nunique())
        })

    # Duplicate rows profile
    duplicate_profiles.append({
        "table_name": file.stem,
        "total_rows": len(df),
        "duplicate_rows": int(df.duplicated().sum()),
        "duplicate_percentage": round(
            df.duplicated().sum() / len(df) * 100, 2
        ) if len(df) else 0
    })

# Save reports
missing_df = pd.DataFrame(missing_profiles)
duplicates_df = pd.DataFrame(duplicate_profiles)

missing_df.to_csv(
    OUTPUT_PATH / "missing_values_profile.csv",
    index=False
)

duplicates_df.to_csv(
    OUTPUT_PATH / "duplicate_profile.csv",
    index=False
)

print("\n========== MISSING VALUES ==========")
print(
    missing_df[missing_df["missing_count"] > 0]
    .sort_values("missing_count", ascending=False)
    .to_string(index=False)
)

print("\n========== DUPLICATE ROWS ==========")
print(duplicates_df.to_string(index=False))

print("\nProfiling completed successfully.")
