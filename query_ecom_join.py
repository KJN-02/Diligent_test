import sqlite3
import pandas as pd

QUERY = """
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
"""

def main():
    conn = sqlite3.connect("ecom.db")
    df = pd.read_sql_query(QUERY, conn)
    print(df.to_string(index=False))
    conn.close()

if __name__ == "__main__":
    main()