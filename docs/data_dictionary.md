# Olist Dataset — Data Dictionary

## 1. Dataset Overview

| Property | Value |
|---|---|
| Source | Olist Brazilian E-Commerce Public Dataset |
| Period | 2016–2018 |
| Country | Brazil |
| Currency | BRL |
| Tables | 9 |

## 2. Table Dictionary

### 2.1 customers — Customer Information

| Column | Description | Key |
|---|---|---|
| customer_id | Customer identifier associated with an order | PK |
| customer_unique_id | Unique customer identifier | |
| customer_zip_code_prefix | Customer ZIP code prefix | |
| customer_city | Customer city | |
| customer_state | Customer state | |

### 2.2 orders — Order Information

| Column | Description | Key |
|---|---|---|
| order_id | Unique order identifier | PK |
| customer_id | Customer associated with the order | FK |
| order_status | Order status | |
| order_purchase_timestamp | Purchase timestamp | |
| order_approved_at | Payment approval timestamp | |
| order_delivered_carrier_date | Handover to carrier timestamp | |
| order_delivered_customer_date | Customer delivery timestamp | |
| order_estimated_delivery_date | Estimated delivery date | |

### 2.3 order_items — Products Within Orders

| Column | Description | Key |
|---|---|---|
| order_id | Associated order identifier | PK, FK |
| order_item_id | Item sequence within an order | PK |
| product_id | Product identifier | FK |
| seller_id | Seller identifier | FK |
| shipping_limit_date | Shipping deadline | |
| price | Item price | |
| freight_value | Freight cost | |

### 2.4 order_payments — Payment Information

| Column | Description | Key |
|---|---|---|
| order_id | Associated order identifier | FK |
| payment_sequential | Payment sequence number | PK |
| payment_type | Payment method | |
| payment_installments | Number of installments | |
| payment_value | Payment amount | |

### 2.5 order_reviews — Customer Reviews

| Column | Description | Key |
|---|---|---|
| review_id | Review identifier | |
| order_id | Associated order identifier | FK |
| review_score | Customer rating | |
| review_comment_title | Review title | |
| review_comment_message | Review text | |
| review_creation_date | Review creation date | |
| review_answer_timestamp | Review response timestamp | |

### 2.6 products — Product Information

| Column | Description | Key |
|---|---|---|
| product_id | Unique product identifier | PK |
| product_category_name | Product category | FK* |
| product_name_length | Product name length | |
| product_description_length | Product description length | |
| product_photos_qty | Number of product photos | |
| product_weight_g | Product weight in grams | |
| product_length_cm | Product length | |
| product_height_cm | Product height | |
| product_width_cm | Product width | |

### 2.7 sellers — Seller Information

| Column | Description | Key |
|---|---|---|
| seller_id | Unique seller identifier | PK |
| seller_zip_code_prefix | Seller ZIP code prefix | |
| seller_city | Seller city | |
| seller_state | Seller state | |

### 2.8 geolocation — Geographic Information

| Column | Description | Key |
|---|---|---|
| geolocation_zip_code_prefix | ZIP code prefix | |
| geolocation_lat | Latitude | |
| geolocation_lng | Longitude | |
| geolocation_city | City | |
| geolocation_state | State | |

### 2.9 product_category_name_translation — Category Translation

| Column | Description | Key |
|---|---|---|
| product_category_name | Original Portuguese category | PK |
| product_category_name_english | English category translation | |

*FK indicates a logical relationship to the category translation table. It must be validated during profiling.*

## 3. Key Relationships

| Parent Table | Parent Key | Child Table | Foreign Key |
|---|---|---|---|
| customers | customer_id | orders | customer_id |
| orders | order_id | order_items | order_id |
| orders | order_id | order_payments | order_id |
| orders | order_id | order_reviews | order_id |
| products | product_id | order_items | product_id |
| sellers | seller_id | order_items | seller_id |
| product_category_name_translation | product_category_name | products | product_category_name |

## 4. Important Data Characteristics

- One customer can place multiple orders.
- One order can contain multiple products.
- One order can involve multiple sellers.
- One order can have multiple payment records.
- One order can have multiple review records.
- Geolocation ZIP code prefixes are not guaranteed to be unique.

## 5. Data Limitations

The following issues require further investigation:

- Missing values
- Duplicate records
- Primary key uniqueness
- Foreign key integrity
- Date and numeric anomalies
- Availability of return and refund information
- Availability of marketing expenditure data

## 6. Source Dataset Context

The dataset represents Brazilian e-commerce activity from 2016–2018. It is used as a source for building the MarketFlow analytical system, but it does not represent actual Azerbaijani marketplace transactions.