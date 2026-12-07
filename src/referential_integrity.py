
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "raw"
OUTPUT_PATH = PROJECT_ROOT / "docs" / "data_quality"

OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

relationships = [
    {
        "child_table": "olist_orders_dataset",
        "child_column": "customer_id",
        "parent_table": "olist_customers_dataset",
        "parent_column": "customer_id",
    },
    {
        "child_table": "olist_order_items_dataset",
        "child_column": "order_id",
        "parent_table": "olist_orders_dataset",
        "parent_column": "order_id",
    },
    {
        "child_table": "olist_order_items_dataset",
        "child_column": "product_id",
        "parent_table": "olist_products_dataset",
        "parent_column": "product_id",
    },
    {
        "child_table": "olist_order_items_dataset",
        "child_column": "seller_id",
        "parent_table": "olist_sellers_dataset",
        "parent_column": "seller_id",
    },
    {
        "child_table": "olist_order_payments_dataset",
        "child_column": "order_id",
        "parent_table": "olist_orders_dataset",
        "parent_column": "order_id",
    },
    {
        "child_table": "olist_order_reviews_dataset",
        "child_column": "order_id",
        "parent_table": "olist_orders_dataset",
        "parent_column": "order_id",
    },
    {
        "child_table": "olist_products_dataset",
        "child_column": "product_category_name",
        "parent_table": "product_category_name_translation",
        "parent_column": "product_category_name",
    },
]

results = []

for relationship in relationships:
    child_path = DATA_PATH / f"{relationship['child_table']}.csv"
    parent_path = DATA_PATH / f"{relationship['parent_table']}.csv"

    child = pd.read_csv(
        child_path,
        usecols=[relationship["child_column"]]
    )

    parent = pd.read_csv(
        parent_path,
        usecols=[relationship["parent_column"]]
    )

    child_column = relationship["child_column"]
    parent_column = relationship["parent_column"]

    parent_values = set(parent[parent_column].dropna())

    child_values = child[child_column]

    null_count = int(child_values.isna().sum())

    non_null_values = child_values.dropna()

    orphan_mask = ~non_null_values.isin(parent_values)
    orphan_count = int(orphan_mask.sum())

    orphan_values = (
        non_null_values[orphan_mask]
        .drop_duplicates()
        .astype(str)
        .head(10)
        .tolist()
    )

    results.append({
        "child_table": relationship["child_table"],
        "child_column": child_column,
        "parent_table": relationship["parent_table"],
        "parent_column": parent_column,
        "child_rows": len(child),
        "null_fk_rows": null_count,
        "orphan_rows": orphan_count,
        "orphan_percentage": round(
            orphan_count / len(non_null_values) * 100, 2
        ) if len(non_null_values) else 0,
        "orphan_value_samples": "; ".join(orphan_values),
    })

result_df = pd.DataFrame(results)

result_df.to_csv(
    OUTPUT_PATH / "referential_integrity.csv",
    index=False
)

print("\n========== REFERENTIAL INTEGRITY ==========")
print(result_df.to_string(index=False))

print("\nReport saved to docs/data_quality/referential_integrity.csv")
