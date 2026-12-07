
from pathlib import Path
import pandas as pd

# Project paths
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw"
OUTPUT_PATH = ROOT / "docs" / "data_quality"

OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

# Load orders
orders = pd.read_csv(
    DATA_PATH / "olist_orders_dataset.csv",
    parse_dates=[
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ],
)

# Define exception conditions
conditions = {
    "delivered_without_delivery_date": (
        (orders["order_status"] == "delivered")
        & orders["order_delivered_customer_date"].isna()
    ),

    "carrier_date_before_purchase": (
        orders["order_delivered_carrier_date"].notna()
        & (
            orders["order_delivered_carrier_date"]
            < orders["order_purchase_timestamp"]
        )
    ),

    "customer_delivery_before_carrier": (
        orders["order_delivered_customer_date"].notna()
        & orders["order_delivered_carrier_date"].notna()
        & (
            orders["order_delivered_customer_date"]
            < orders["order_delivered_carrier_date"]
        )
    ),
}

# Extract exception records
exception_frames = []

for rule_name, condition in conditions.items():
    exceptions = orders.loc[condition].copy()

    exceptions["rule_name"] = rule_name

    exception_frames.append(exceptions)

# Combine all exceptions
result = pd.concat(
    exception_frames,
    ignore_index=True,
)

# Keep relevant columns
result = result[
    [
        "order_id",
        "order_status",
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
        "rule_name",
    ]
]

# Save report
output_file = OUTPUT_PATH / "order_rule_exceptions.csv"
result.to_csv(output_file, index=False)

print("\n========== ORDER RULE EXCEPTIONS ==========")
print(f"Exception records: {len(result)}")
print("\nExceptions by rule:")
print(result["rule_name"].value_counts().to_string())

print(f"\nReport saved to {output_file.relative_to(ROOT)}")
