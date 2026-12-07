
from pathlib import Path
import pandas as pd

# Project paths
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw"
OUTPUT_PATH = ROOT / "docs" / "data_quality"

OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

# Load product characteristics
columns = [
    "product_id",
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm",
]

products = pd.read_csv(
    DATA_PATH / "olist_products_dataset.csv",
    usecols=columns,
)

# Identify invalid and missing numeric values
numeric_columns = [
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm",
]

invalid_mask = (
    products[numeric_columns].notna()
    & (products[numeric_columns] <= 0)
).any(axis=1)

missing_mask = products[numeric_columns].isna().any(axis=1)

# Extract products with invalid or missing characteristics
exceptions = products[invalid_mask | missing_mask].copy()

# Add exception type
exceptions["exception_type"] = "missing_or_nonpositive_characteristic"

# Save report
output_file = OUTPUT_PATH / "product_numeric_exceptions.csv"
exceptions.to_csv(output_file, index=False)

print("\n========== PRODUCT NUMERIC EXCEPTIONS ==========")
print(f"Products with exceptions: {len(exceptions)}")
print(f"Products with nonpositive values: {int(invalid_mask.sum())}")
print(f"Products with missing values: {int(missing_mask.sum())}")

print("\nException counts by column:")

for column in numeric_columns:
    nonpositive_count = int(
        (products[column].notna() & (products[column] <= 0)).sum()
    )
    missing_count = int(products[column].isna().sum())

    print(
        f"{column}: "
        f"nonpositive={nonpositive_count}, "
        f"missing={missing_count}"
    )

print(f"\nReport saved to {output_file.relative_to(ROOT)}")
