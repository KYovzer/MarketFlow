
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "raw"
OUTPUT_PATH = PROJECT_ROOT / "docs"

# Categorical distributions
categorical_columns = {
    "olist_orders_dataset": ["order_status"],
    "olist_order_payments_dataset": ["payment_type"],
    "olist_order_reviews_dataset": ["review_score"],
    "olist_customers_dataset": ["customer_state"],
}

for table_name, columns in categorical_columns.items():
    df = pd.read_csv(DATA_PATH / f"{table_name}.csv")

    for column in columns:
        distribution = (
            df[column]
            .value_counts(dropna=False)
            .rename_axis("value")
            .reset_index(name="count")
        )

        distribution["percentage"] = (
            distribution["count"] / len(df) * 100
        ).round(2)

        output_file = (
            OUTPUT_PATH /
            f"{table_name}_{column}_distribution.csv"
        )

        distribution.to_csv(output_file, index=False)

        print(f"\n========== {column.upper()} ==========")
        print(distribution.to_string(index=False))

print("\nDistribution profiling completed.")
