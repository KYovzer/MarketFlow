# Data Profiling Report — Olist Dataset

## 1. Overview

**Dataset:** Olist Brazilian E-Commerce Public Dataset  
**Period:** September 2016 – October 2018  
**Tables analyzed:** 9  
**Profiling tools:** Python, Pandas

The purpose of this profiling stage is to evaluate the structure, completeness, uniqueness, temporal characteristics, numerical distributions, and statistical anomalies of the source dataset.

## 2. Missing Values Analysis

The following columns contain missing values:

| Table | Column | Missing | Percentage |
|---|---|---:|---:|
| order_reviews | review_comment_title | 87,656 | 88.34% |
| order_reviews | review_comment_message | 58,247 | 58.70% |
| orders | order_delivered_customer_date | 2,965 | 2.98% |
| orders | order_delivered_carrier_date | 1,783 | 1.79% |
| products | product_category_name | 610 | 1.85% |
| products | product_description_lenght | 610 | 1.85% |
| products | product_name_lenght | 610 | 1.85% |
| products | product_photos_qty | 610 | 1.85% |
| orders | order_approved_at | 160 | 0.16% |
| products | product_weight_g | 2 | 0.01% |
| products | product_length_cm | 2 | 0.01% |
| products | product_height_cm | 2 | 0.01% |
| products | product_width_cm | 2 | 0.01% |

**Observations:**
- Review comments have substantial missingness.
- Delivery timestamps are missing for some orders.
- Several product attributes are missing for the same 610 products.
- Missing values require contextual investigation before any cleaning decisions.

## 3. Duplicate Analysis

| Table | Total Rows | Duplicate Rows | Percentage |
|---|---:|---:|---:|
| customers | 99,441 | 0 | 0.00% |
| geolocation | 1,000,163 | 261,831 | 26.18% |
| order_items | 112,650 | 0 | 0.00% |
| order_payments | 103,886 | 0 | 0.00% |
| order_reviews | 99,224 | 0 | 0.00% |
| orders | 99,441 | 0 | 0.00% |
| products | 32,951 | 0 | 0.00% |
| sellers | 3,095 | 0 | 0.00% |
| product_category_name_translation | 71 | 0 | 0.00% |

**Observation:**

The geolocation table contains 261,831 fully duplicated rows. These records require further investigation before deciding whether they can be removed.

No full-row duplicates were identified in the other eight tables.

## 4. Key Uniqueness Analysis

All eight tested candidate key definitions passed the uniqueness checks.

| Table | Candidate Key | Duplicate Keys | Null Key Rows |
|---|---|---:|---:|
| customers | customer_id | 0 | 0 |
| orders | order_id | 0 | 0 |
| order_items | order_id + order_item_id | 0 | 0 |
| order_payments | order_id + payment_sequential | 0 | 0 |
| order_reviews | review_id + order_id | 0 | 0 |
| products | product_id | 0 | 0 |
| sellers | seller_id | 0 | 0 |
| product_category_name_translation | product_category_name | 0 | 0 |

**Observation:**

All tested candidate keys are unique and contain no null values.

The order_reviews table uses a composite candidate key because review_id alone is not assumed to be unique.

Geolocation was excluded from candidate primary key testing.

## 5. Date Profiling

| Table | Column | Missing / Invalid | Minimum Date | Maximum Date |
|---|---|---:|---|---|
| orders | order_purchase_timestamp | 0 | 2016-09-04 | 2018-10-17 |
| orders | order_approved_at | 160 | 2016-09-15 | 2018-09-03 |
| orders | order_delivered_carrier_date | 1,783 | 2016-10-08 | 2018-09-11 |
| orders | order_delivered_customer_date | 2,965 | 2016-10-11 | 2018-10-17 |
| orders | order_estimated_delivery_date | 0 | 2016-09-30 | 2018-11-12 |
| order_items | shipping_limit_date | 0 | 2016-09-19 | 2020-04-09 |
| order_reviews | review_creation_date | 0 | 2016-10-02 | 2018-08-31 |
| order_reviews | review_answer_timestamp | 0 | 2016-10-07 | 2018-10-29 |

**Observations:**
- The purchase timestamp covers September 2016 to October 2018.
- Delivery-related timestamps contain missing values.
- The maximum shipping_limit_date extends into April 2020 and requires investigation.
- The estimated delivery dates extend beyond the last purchase date, which can occur for orders placed near the end of the dataset period.

## 6. Numeric Profiling

| Metric | Mean | Median | Min | Max |
|---|---:|---:|---:|---:|
| price | 120.65 | 74.99 | 0.85 | 6,735.00 |
| freight_value | 19.99 | 16.26 | 0.00 | 409.68 |
| payment_value | 154.10 | 100.00 | 0.00 | 13,664.08 |
| payment_installments | 2.85 | 1.00 | 0 | 24 |
| review_score | 4.09 | 5.00 | 1 | 5 |
| product_weight_g | 2,276.47 | 700.00 | 0 | 40,425 |
| product_length_cm | 30.82 | 25.00 | 7 | 105 |
| product_height_cm | 16.94 | 13.00 | 2 | 105 |
| product_width_cm | 23.20 | 20.00 | 6 | 118 |
| product_photos_qty | 2.19 | 1.00 | 1 | 20 |

**Observations:**
- Price and payment value have means substantially above their medians.
- Product weight has a large difference between its mean and median.
- Zero values were identified in freight_value, payment_value, payment_installments, and product_weight_g.
- These values require business-context validation.

## 7. Categorical Distribution Analysis

### Order Status

| Status | Count | Percentage |
|---|---:|---:|
| delivered | 96,478 | 97.02% |
| shipped | 1,107 | 1.11% |
| canceled | 625 | 0.63% |
| unavailable | 609 | 0.61% |
| invoiced | 314 | 0.32% |
| processing | 301 | 0.30% |
| created | 5 | 0.01% |
| approved | 2 | 0.00% |

### Payment Type

| Type | Count | Percentage |
|---|---:|---:|
| credit_card | 76,795 | 73.92% |
| boleto | 19,784 | 19.04% |
| voucher | 5,775 | 5.56% |
| debit_card | 1,529 | 1.47% |
| not_defined | 3 | 0.00% |

### Review Score

| Score | Count | Percentage |
|---|---:|---:|
| 5 | 57,328 | 57.78% |
| 4 | 19,142 | 19.29% |
| 3 | 8,179 | 8.24% |
| 2 | 3,151 | 3.18% |
| 1 | 11,424 | 11.51% |

### Customer State

The largest customer concentrations are:

| State | Count | Percentage |
|---|---:|---:|
| SP | 41,746 | 41.98% |
| RJ | 12,852 | 12.92% |
| MG | 11,635 | 11.70% |
| RS | 5,466 | 5.50% |
| PR | 5,045 | 5.07% |

**Observations:**
- Delivered orders represent 97.02% of order records.
- Credit cards dominate payment records.
- Review scores are concentrated around 4 and 5.
- São Paulo accounts for 41.98% of customer records.

Percentages refer to the respective table records, not necessarily unique orders or monetary amounts.

## 8. Outlier Detection — IQR Method

The Interquartile Range method was used to identify potential statistical outliers.

| Column | Lower Bound | Upper Bound | Outliers | Percentage |
|---|---:|---:|---:|---:|
| price | -102.60 | 277.40 | 8,427 | 7.48% |
| freight_value | 0.98 | 33.25 | 12,134 | 10.77% |
| payment_value | -115.78 | 344.41 | 7,981 | 7.68% |
| payment_installments | -3.50 | 8.50 | 6,313 | 6.08% |
| product_weight_g | -2,100.00 | 4,300.00 | 4,551 | 13.81% |
| product_length_cm | -12.00 | 68.00 | 1,380 | 4.19% |
| product_height_cm | -11.50 | 40.50 | 1,892 | 5.74% |
| product_width_cm | -7.50 | 52.50 | 912 | 2.77% |
| product_photos_qty | -2.00 | 6.00 | 849 | 2.63% |

**Observations:**
- Product weight has the highest outlier percentage.
- Freight value also shows a considerable number of statistical outliers.
- Large product prices and payment values require further investigation.
- IQR outliers are not automatically invalid records.

No records were removed or modified during profiling.

## 9. Limitations and Follow-up Work

The profiling stage identifies potential issues but does not establish their business meaning.

The following tasks are deferred to Day 9:

- Validate foreign key relationships.
- Investigate orphan records.
- Check logical consistency between order statuses and timestamps.
- Investigate zero and negative numeric values.
- Investigate suspicious date ranges.
- Examine geolocation duplicates.
- Create a Data Quality Issue Log.

## 10. Conclusion

The Olist dataset contains nine related tables with sufficient structure for further analytical and engineering work.

The initial profiling identified:
- Missing values in reviews, orders, and product attributes.
- A high number of full-row duplicates in geolocation.
- Eight candidate key definitions passing uniqueness checks.
- A purchase period spanning September 2016 to October 2018.
- Potential numeric outliers across prices, payments, freight, and product attributes.
- Strong concentration of customer records in São Paulo.

The dataset is suitable for continuing the project, subject to the data quality investigations planned for Day 9.

No data cleaning or record deletion was performed during this stage.