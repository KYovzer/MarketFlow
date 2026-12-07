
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
    ]
)

# Business rule checks
checks = []

def add_check(rule_name, condition, description):
    invalid_rows = orders[condition]

    checks.append({
        "rule_name": rule_name,
        "invalid_rows": len(invalid_rows),
        "description": description,
    })

    return invalid_rows


# Rule 1: Delivered orders should have a customer delivery date
add_check(
    "delivered_without_delivery_date",
    (orders["order_status"] == "delivered")
    & orders["order_delivered_customer_date"].isna(),
    "Delivered orders should have a customer delivery timestamp",
)

# Rule 2: Delivery date should not be earlier than purchase date
add_check(
    "delivery_before_purchase",
    orders["order_delivered_customer_date"].notna()
    & (
        orders["order_delivered_customer_date"]
        < orders["order_purchase_timestamp"]
    ),
    "Customer delivery timestamp should not precede purchase timestamp",
)

# Rule 3: Carrier handoff should not be earlier than purchase date
add_check(
    "carrier_date_before_purchase",
    orders["order_delivered_carrier_date"].notna()
    & (
        orders["order_delivered_carrier_date"]
        < orders["order_purchase_timestamp"]
    ),
    "Carrier handoff timestamp should not precede purchase timestamp",
)

# Rule 4: Customer delivery should not precede carrier handoff
add_check(
    "customer_delivery_before_carrier",
    orders["order_delivered_customer_date"].notna()
    & orders["order_delivered_carrier_date"].notna()
    & (
        orders["order_delivered_customer_date"]
        < orders["order_delivered_carrier_date"]
    ),
    "Customer delivery should not precede carrier handoff",
)

# Rule 5: Approval should not be earlier than purchase
add_check(
    "approval_before_purchase",
    orders["order_approved_at"].notna()
    & (
        orders["order_approved_at"]
        < orders["order_purchase_timestamp"]
    ),
    "Approval timestamp should not precede purchase timestamp",
)

# Rule 6: Customer delivery should not be later than estimated delivery
add_check(
    "delivery_after_estimated_date",
    orders["order_delivered_customer_date"].notna()
    & (
        orders["order_delivered_customer_date"]
        > orders["order_estimated_delivery_date"]
    ),
    "Customer delivery after estimated date (late delivery)",
)

# Create report
report = pd.DataFrame(checks)

print("\n========== ORDER BUSINESS RULES ==========")
print(report.to_string(index=False))

output_file = OUTPUT_PATH / "order_business_rules.csv"
report.to_csv(output_file, index=False)

print(f"\nReport saved to {output_file.relative_to(ROOT)}")
