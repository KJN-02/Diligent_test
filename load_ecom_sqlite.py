import sqlite3
import pandas as pd

def main():
    conn = sqlite3.connect('ecom.db')
    conn.execute('PRAGMA foreign_keys = ON')
    conn.executescript(
        """
        DROP TABLE IF EXISTS payments;
        DROP TABLE IF EXISTS order_items;
        DROP TABLE IF EXISTS orders;
        DROP TABLE IF EXISTS products;
        DROP TABLE IF EXISTS customers;

        CREATE TABLE customers (
            customer_id TEXT PRIMARY KEY,
            name TEXT,
            age INTEGER,
            email TEXT,
            city TEXT,
            join_date TEXT
        );

        CREATE TABLE products (
            product_id TEXT PRIMARY KEY,
            name TEXT,
            category TEXT,
            price REAL,
            stock INTEGER
        );

        CREATE TABLE orders (
            order_id TEXT PRIMARY KEY,
            customer_id TEXT,
            order_date TEXT,
            total_amount REAL,
            FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
        );

        CREATE TABLE order_items (
            order_item_id TEXT PRIMARY KEY,
            order_id TEXT,
            product_id TEXT,
            quantity INTEGER,
            item_price REAL,
            FOREIGN KEY(order_id) REFERENCES orders(order_id),
            FOREIGN KEY(product_id) REFERENCES products(product_id)
        );

        CREATE TABLE payments (
            payment_id TEXT PRIMARY KEY,
            order_id TEXT,
            payment_method TEXT,
            payment_status TEXT,
            payment_date TEXT,
            FOREIGN KEY(order_id) REFERENCES orders(order_id)
        );
        """
    )

    customers = pd.read_csv('customers.csv')
    products = pd.read_csv('products.csv')
    orders = pd.read_csv('orders.csv')
    order_items = pd.read_csv('order_items.csv')
    payments = pd.read_csv('payments.csv')

    customers.to_sql('customers', conn, if_exists='append', index=False, method='multi')
    print(f"Loaded customers: {len(customers)} rows")

    products.to_sql('products', conn, if_exists='append', index=False, method='multi')
    print(f"Loaded products: {len(products)} rows")

    orders.to_sql('orders', conn, if_exists='append', index=False, method='multi')
    print(f"Loaded orders: {len(orders)} rows")

    order_items.to_sql('order_items', conn, if_exists='append', index=False, method='multi')
    print(f"Loaded order_items: {len(order_items)} rows")

    payments.to_sql('payments', conn, if_exists='append', index=False, method='multi')
    print(f"Loaded payments: {len(payments)} rows")

    conn.close()

if __name__ == '__main__':
    main()