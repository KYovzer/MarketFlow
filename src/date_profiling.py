
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "raw"
OUTPUT_PATH = PROJECT_ROOT / "docs"

date_columns = {
    "olist_orders_dataset": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ],
    "olist_order_items_dataset": [
        "shipping_limit_date",
    ],
    "olist_order_reviews_dataset": [
        "review_creation_date",
        "review_answer_timestamp",
    ],
}

results = []

for table_name, columns in date_columns.items():
    df = pd.read_csv(DATA_PATH / f"{table_name}.csv")

    for column in columns:
        dates = pd.to_datetime(df[column], errors="coerce")

        results.append({
            "table_name": table_name,
            "column_name": column,
            "total_rows": len(df),
            "missing_or_invalid": int(dates.isna().sum()),
            "min_date": dates.min(),
            "max_date": dates.max(),
            "unique_dates": int(dates.nunique()),
        })

result_df = pd.DataFrame(results)

result_df.to_csv(
    OUTPUT_PATH / "date_profiling.csv",
    index=False
)

print("\n========== DATE PROFILING ==========")
print(result_df.to_string(index=False))

print("\nReport saved to docs/date_profiling.csv")
