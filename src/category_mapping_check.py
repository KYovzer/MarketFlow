
from pathlib import Path
import pandas as pd

# Project paths
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw"
OUTPUT_PATH = ROOT / "docs" / "data_quality"

OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

# Load product categories
products = pd.read_csv(
    DATA_PATH / "olist_products_dataset.csv",
    usecols=["product_category_name"]
)

translation = pd.read_csv(
    DATA_PATH / "product_category_name_translation.csv",
    usecols=["product_category_name"]
)

# Get category values from translation table
translated_categories = set(
    translation["product_category_name"].dropna()
)

# Find categories missing from translation table
missing_categories = products[
    products["product_category_name"].notna()
    & ~products["product_category_name"].isin(translated_categories)
]

# Count products per missing category
result = (
    missing_categories["product_category_name"]
    .value_counts()
    .reset_index()
)

result.columns = [
    "category_name",
    "product_count"
]

print("\n========== CATEGORY MAPPING CHECK ==========")
print(result.to_string(index=False))

# Save report
output_file = OUTPUT_PATH / "category_mapping_check.csv"
result.to_csv(output_file, index=False)

print(f"\nReport saved to {output_file.relative_to(ROOT)}")
