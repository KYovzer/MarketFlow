
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "raw"
OUTPUT_PATH = PROJECT_ROOT / "docs"

# Candidate primary keys
key_definitions = {
    "olist_customers_dataset": ["customer_id"],
    "olist_orders_dataset": ["order_id"],
    "olist_order_items_dataset": ["order_id", "order_item_id"],
    "olist_order_payments_dataset": ["order_id", "payment_sequential"],
    "olist_order_reviews_dataset": ["review_id", "order_id"],
    "olist_products_dataset": ["product_id"],
    "olist_sellers_dataset": ["seller_id"],
    "product_category_name_translation": ["product_category_name"],
}

results = []

for table_name, key_columns in key_definitions.items():
    file_path = DATA_PATH / f"{table_name}.csv"
    df = pd.read_csv(file_path)

    duplicate_count = int(
        df.duplicated(subset=key_columns).sum()
    )

    null_key_rows = int(
        df[key_columns].isna().any(axis=1).sum()
    )

    results.append({
        "table_name": table_name,
        "key_columns": " + ".join(key_columns),
        "total_rows": len(df),
        "duplicate_keys": duplicate_count,
        "null_key_rows": null_key_rows,
        "is_unique": duplicate_count == 0 and null_key_rows == 0
    })

result_df = pd.DataFrame(results)

result_df.to_csv(
    OUTPUT_PATH / "key_profiling.csv",
    index=False
)

print("\n========== KEY PROFILING ==========")
print(result_df.to_string(index=False))

print("\nReport saved to docs/key_profiling.csv")
