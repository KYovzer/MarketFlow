# MarketFlow — Dataset Selection

## 1. Selected Dataset

**Name:** Brazilian E-Commerce Public Dataset by Olist

**Provider:** Olist

**Source:** Kaggle

**URL:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

**Format:** CSV

**License:** CC BY-NC-SA 4.0 (verify current terms before redistribution).

## 2. Dataset Overview

The dataset contains anonymized real e-commerce transaction data from Brazil.

It includes approximately:
- 99,442 orders.
- 32,951 products.
- 3,096 sellers.
- 99,442 customer records.
- 9 CSV files.

**Historical period:** 2016–2018.

**Original currency:** BRL.

## 3. Available Data

- Orders
- Customers
- Order Items
- Payments
- Reviews
- Products
- Sellers
- Geolocation
- Product Category Translation

## 4. Suitability Assessment

The dataset supports:

- Revenue and sales analysis.
- Customer behavior analysis.
- Seller performance analysis.
- Product category analysis.
- Order cancellation analysis.
- Delivery performance analysis.

Some analytical requirements have limitations:

- No complete dedicated returns table.
- No marketing expenditure data in the main dataset.
- No direct CAC calculation from the main dataset.
- Original marketplace operates in Brazil, not Azerbaijan.
- Product categories must be checked for electronics coverage.

## 5. Known Limitations

1. Historical data covers 2016–2018.
2. Financial values are denominated in BRL.
3. The dataset does not represent MarketFlow's actual transactions.
4. Some project KPIs may require adjusted definitions.
5. Source order IDs may contain items from multiple sellers.

## 6. Planned Adaptations

- Preserve original source data.
- Create seller-specific order identifiers during transformation.
- Document all assumptions and transformations.
- Avoid presenting Brazilian data as Azerbaijani market statistics.
- Keep source currency information available.

## 7. Decision

**Selected:** Brazilian E-Commerce Public Dataset by Olist.

**Reason:** Its relational structure and available transactional, customer, seller and delivery information make it suitable for the planned analytical project.

**Status:** Selected — pending local download and data profiling.