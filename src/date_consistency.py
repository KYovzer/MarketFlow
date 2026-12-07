
from pathlib import Path
import pandas as pd

# Project paths
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw"
OUTPUT_PATH = ROOT / "docs" / "data_quality"

OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

# Load order dates
orders = pd.read_csv(
    DATA_PATH / "olist_orders_dataset.csv",
    usecols=[
        "order_id",
        "order_purchase_timestamp",
        "order_estimated_delivery_date",
    ],
    parse_dates=[
        "order_purchase_timestamp",
        "order_estimated_delivery_date",
    ],
)

# Check estimated delivery date against purchase date
estimated_date_invalid = (
    orders["order_estimated_delivery_date"].notna()
    & orders["order_purchase_timestamp"].notna()
    & (
        orders["order_estimated_delivery_date"]
        < orders["order_purchase_timestamp"]
    )
)

estimated_exceptions = orders.loc[
    estimated_date_invalid
].copy()

estimated_exceptions["issue"] = (
    "estimated_delivery_before_purchase"
)

# Load order item shipping deadlines
order_items = pd.read_csv(
    DATA_PATH / "olist_order_items_dataset.csv",
    usecols=[
        "order_id",
        "order_item_id",
        "shipping_limit_date",
    ],
    parse_dates=["shipping_limit_date"],
)

# Join purchase date to each order item
items_with_dates = order_items.merge(
    orders[["order_id", "order_purchase_timestamp"]],
    on="order_id",
    how="left",
)

# Check shipping deadline against purchase date
shipping_invalid = (
    items_with_dates["shipping_limit_date"].notna()
    & items_with_dates["order_purchase_timestamp"].notna()
    & (
        items_with_dates["shipping_limit_date"]
        < items_with_dates["order_purchase_timestamp"]
    )
)

shipping_exceptions = items_with_dates.loc[
    shipping_invalid
].copy()

shipping_exceptions["issue"] = (
    "shipping_limit_before_purchase"
)

# Combine exception records
estimated_exceptions = estimated_exceptions[
    [
        "order_id",
        "order_purchase_timestamp",
        "order_estimated_delivery_date",
        "issue",
    ]
]

shipping_exceptions = shipping_exceptions[
    [
        "order_id",
        "order_item_id",
        "order_purchase_timestamp",
        "shipping_limit_date",
        "issue",
    ]
]

# Save separate reports
estimated_file = (
    OUTPUT_PATH / "estimated_delivery_date_exceptions.csv"
)
shipping_file = (
    OUTPUT_PATH / "shipping_limit_date_exceptions.csv"
)

estimated_exceptions.to_csv(
    estimated_file,
    index=False,
)

shipping_exceptions.to_csv(
    shipping_file,
    index=False,
)

# Print summary
print("\n========== DATE CONSISTENCY ==========")

print(
    "Estimated delivery before purchase:",
    len(estimated_exceptions),
)

print(
    "Shipping limit before purchase:",
    len(shipping_exceptions),
)

print(
    "\nReports saved to:",
    "docs/data_quality/",
)
