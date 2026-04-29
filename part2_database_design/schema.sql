-- Database Schema
CREATE TABLE product (
    id SERIAL PRIMARY KEY,
    name TEXT,
    sku TEXT UNIQUE,
    price DECIMAL(10,2)
);
