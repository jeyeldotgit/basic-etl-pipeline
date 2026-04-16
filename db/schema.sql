CREATE TABLE IF NOT EXISTS products (
    id INT PRIMARY KEY,
    title TEXT,
    price FLOAT,
    category TEXT
);

CREATE TABLE IF NOT EXISTS ratings (
    product_id INT,
    rate FLOAT,
    count INT,
    FOREIGN KEY (product_id) REFERENCES products(id)
);