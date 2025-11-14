# E-commerce Synthetic Dataset and SQLite Loader

## Overview
- Generates and ships 5 linked CSV datasets: `customers`, `products`, `orders`, `order_items`, `payments`.
- Loads the datasets into a local SQLite database `ecom.db` via Python.
- Provides a ready-to-run joined query script to explore the data.

## Files
- `customers.csv` — customer_id, name, age, email, city, join_date
- `products.csv` — product_id, name, category, price, stock
- `orders.csv` — order_id, customer_id, order_date, total_amount
- `order_items.csv` — order_item_id, order_id, product_id, quantity, item_price
- `payments.csv` — payment_id, order_id, payment_method, payment_status, payment_date
- `load_ecom_sqlite.py` — loads CSVs into `ecom.db`
- `query_ecom_join.py` — runs a multi-table JOIN and prints results 

## Prerequisites
- Python 3.8+
- Install dependencies:
  - `pip install pandas`


## Load Data into SQLite
- Run: `python load_ecom_sqlite.py`
- Creates `ecom.db` and prints confirmation for each table load.
- Foreign keys are enabled and enforced.

## Run the Joined Query
- Run: `python query_ecom_join.py`
- Prints a table with:
  - customer name, city, order_id, order_date
  - product name, quantity, item_price
  - total_amount, payment_method, payment_status
- Results sorted by `order_date` (newest first).

## SQL Query
```sql
SELECT
  c.name AS customer_name,
  c.city,
  o.order_id,
  o.order_date,
  p.name AS product_name,
  oi.quantity,
  oi.item_price,
  o.total_amount,
  pay.payment_method,
  pay.payment_status
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
JOIN order_items AS oi ON oi.order_id = o.order_id
JOIN products AS p ON p.product_id = oi.product_id
JOIN payments AS pay ON pay.order_id = o.order_id
ORDER BY o.order_date DESC;
```

## Data Model Notes
- `orders.total_amount` sums its line items; each sample order has one item for traceability.
- `order_items.item_price` matches `products.price` for the linked product.
- Dates are realistic within 2020–2024; payments occur same or next day.

## Project Structure
```
.
├── customers.csv
├── products.csv
├── orders.csv
├── order_items.csv
├── payments.csv
├── load_ecom_sqlite.py
├── query_ecom_join.py
└── README.md
```

## License
- Add your preferred license (e.g., MIT) if publishing publicly.