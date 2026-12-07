
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "raw"
OUTPUT_PATH = PROJECT_ROOT / "docs"

numeric_columns = {
    "olist_order_items_dataset": ["price", "freight_value"],
    "olist_order_payments_dataset": [
        "payment_value", "payment_installments"
    ],
    "olist_products_dataset": [
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm",
        "product_photos_qty",
    ],
}

results = []

for table_name, columns in numeric_columns.items():
    df = pd.read_csv(DATA_PATH / f"{table_name}.csv")

    for column in columns:
        series = df[column].dropna()

        q25 = series.quantile(0.25)
        q75 = series.quantile(0.75)
        iqr = q75 - q25

        lower_bound = q25 - 1.5 * iqr
        upper_bound = q75 + 1.5 * iqr

        outliers = series[
            (series < lower_bound) | (series > upper_bound)
        ]

        results.append({
            "table_name": table_name,
            "column_name": column,
            "lower_bound": round(lower_bound, 2),
            "upper_bound": round(upper_bound, 2),
            "outlier_count": len(outliers),
            "outlier_percentage": round(
                len(outliers) / len(series) * 100, 2
            ),
        })

result_df = pd.DataFrame(results)

result_df.to_csv(
    OUTPUT_PATH / "outlier_profiling.csv",
    index=False
)

print("\n========== OUTLIER PROFILING ==========")
print(result_df.to_string(index=False))

print("\nReport saved to docs/outlier_profiling.csv")
