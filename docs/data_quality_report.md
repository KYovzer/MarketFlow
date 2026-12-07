
# Day 9 — Data Quality Report

## 1. Objective

The objective of Day 9 was to evaluate the quality and consistency of the Olist dataset before loading and transforming it for the MarketFlow analytics project.

The following areas were checked:

- Referential integrity
- Category mapping
- Order business rules
- Numeric validity
- Date consistency
- Duplicate records

Raw source files were not modified during these checks.

## 2. Referential Integrity

The following relationships were validated:

| Relationship | Orphan rows |
|---|---:|
| Orders → Customers | 0 |
| Order Items → Orders | 0 |
| Order Items → Products | 0 |
| Order Items → Sellers | 0 |
| Payments → Orders | 0 |
| Reviews → Orders | 0 |

The main relationships passed referential integrity checks.

### Category Mapping

The product category translation table does not contain mappings for 13 product records:

| Category | Product count |
|---|---:|
| portateis_cozinha_e_preparadores_de_alimentos | 10 |
| pc_gamer | 3 |

Additionally, 610 products have a missing category value.

These records will require special handling during transformation.

## 3. Order Business Rules

The following temporal exceptions were detected:

| Rule | Exception records |
|---|---:|
| Delivered orders without delivery date | 8 |
| Delivery before purchase | 0 |
| Carrier date before purchase | 166 |
| Customer delivery before carrier handoff | 23 |
| Approval before purchase | 0 |

A total of 197 exception records were identified across these rules.

The number represents exception instances and may not equal the number of unique orders.

### Late Delivery

There are 7,827 delivered orders with a delivery timestamp later than the estimated delivery date.

This is an operational performance indicator rather than an automatic data quality error.

## 4. Numeric Validity

The following issues were identified in product attributes:

| Field | Nonpositive values | Missing values |
|---|---:|---:|
| product_weight_g | 4 | 2 |
| product_length_cm | 0 | 2 |
| product_height_cm | 0 | 2 |
| product_width_cm | 0 | 2 |

Six product records were reported with exceptions.

The main transactional numeric fields passed the tested validity rules:

- Product price greater than zero
- Freight value not negative
- Payment value not negative
- Payment installments not negative

Product records with invalid or missing physical attributes should be retained and handled appropriately during transformation.

## 5. Date Consistency

Two additional date consistency checks were performed:

| Rule | Exceptions |
|---|---:|
| Estimated delivery date before purchase | 0 |
| Shipping limit date before purchase | 0 |

Both checks passed.

## 6. Geolocation Duplicates

The geolocation dataset contains 1,000,163 rows.

| Metric | Result |
|---|---:|
| Full-row duplicate records | 261,831 |
| Full-row duplicate percentage | 26.18% |
| Rows after exact deduplication | 738,332 |
| Unique ZIP prefixes | 19,015 |
| Unique coordinate pairs | 718,463 |
| ZIP prefixes with multiple coordinates | 17,781 |
| Unique ZIP + coordinate records | 720,154 |
| Additional repeated ZIP + coordinate records after exact deduplication | 18,178 |

A ZIP prefix is not a unique geographic identifier for a single coordinate.

Exact duplicate rows can be removed from a transformed copy of the dataset, while the raw source remains unchanged.

## 7. Data Quality Decisions

The following decisions were made:

1. Preserve all raw source files.
2. Do not delete records based only on statistical outlier detection.
3. Investigate and handle missing product categories during transformation.
4. Preserve products with missing or invalid physical attributes.
5. Treat temporal exceptions as records requiring review rather than automatically deleting them.
6. Remove exact geolocation duplicates only in a transformed dataset, if required.
7. Keep multiple coordinates per ZIP prefix because they represent distinct geographic points.

## 8. Conclusion

The dataset passed most of the tested referential integrity, numeric validity, and date consistency rules.

The main issues identified are:

- Missing and unmapped product categories
- Temporal exceptions in order records
- Missing or nonpositive product physical attributes
- Duplicate geolocation records

The raw dataset remains unchanged.

Day 9 — Data Quality is complete.
