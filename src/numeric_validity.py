
from pathlib import Path
import pandas as pd

# Project paths
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw"
OUTPUT_PATH = ROOT / "docs" / "data_quality"

OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

# Columns and rules to validate
checks = [
    {
        "table": "olist_order_items_dataset.csv",
        "column": "price",
        "rule": "price <= 0",
        "description": "Product price should be greater than zero",
    },
    {
        "table": "olist_order_items_dataset.csv",
        "column": "freight_value",
        "rule": "freight_value < 0",
        "description": "Freight value should not be negative",
    },
    {
        "table": "olist_order_payments_dataset.csv",
        "column": "payment_value",
        "rule": "payment_value < 0",
        "description": "Payment value should not be negative",
    },
    {
        "table": "olist_order_payments_dataset.csv",
        "column": "payment_installments",
        "rule": "payment_installments < 0",
        "description": "Installments should not be negative",
    },
    {
        "table": "olist_products_dataset.csv",
        "column": "product_weight_g",
        "rule": "product_weight_g <= 0",
        "description": "Product weight should be greater than zero",
    },
    {
        "table": "olist_products_dataset.csv",
        "column": "product_length_cm",
        "rule": "product_length_cm <= 0",
        "description": "Product length should be greater than zero",
    },
    {
        "table": "olist_products_dataset.csv",
        "column": "product_height_cm",
        "rule": "product_height_cm <= 0",
        "description": "Product height should be greater than zero",
    },
    {
        "table": "olist_products_dataset.csv",
        "column": "product_width_cm",
        "rule": "product_width_cm <= 0",
        "description": "Product width should be greater than zero",
    },
]

results = []

for check in checks:
    file_path = DATA_PATH / check["table"]

    df = pd.read_csv(
        file_path,
        usecols=[check["column"]],
    )

    values = df[check["column"]]

    if "<= 0" in check["rule"]:
        invalid_mask = values.notna() & (values <= 0)
    else:
        invalid_mask = values.notna() & (values < 0)

    results.append({
        "table": check["table"],
        "column": check["column"],
        "rule": check["rule"],
        "invalid_rows": int(invalid_mask.sum()),
        "null_rows": int(values.isna().sum()),
        "description": check["description"],
    })

report = pd.DataFrame(results)

print("\n========== NUMERIC VALIDITY ==========")
print(report.to_string(index=False))

output_file = OUTPUT_PATH / "numeric_validity.csv"
report.to_csv(output_file, index=False)

print(f"\nReport saved to {output_file.relative_to(ROOT)}")
