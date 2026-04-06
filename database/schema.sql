-- Supply Chain Database Schema
CREATE DATABASE IF NOT EXISTS supply_chain_db;
USE supply_chain_db;

CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id     INT AUTO_INCREMENT PRIMARY KEY,
    name            VARCHAR(120) NOT NULL,
    country         VARCHAR(80)  NOT NULL,
    contact_email   VARCHAR(120),
    lead_time_days  INT          NOT NULL DEFAULT 7,
    reliability_score DECIMAL(5,2) DEFAULT 85.00
);

CREATE TABLE IF NOT EXISTS products (
    product_id      INT AUTO_INCREMENT PRIMARY KEY,
    name            VARCHAR(150) NOT NULL,
    sku             VARCHAR(50)  UNIQUE NOT NULL,
    category        VARCHAR(80),
    unit_price      DECIMAL(10,2) NOT NULL,
    unit_of_measure VARCHAR(30)  DEFAULT 'units'
);

CREATE TABLE IF NOT EXISTS warehouses (
    warehouse_id        INT AUTO_INCREMENT PRIMARY KEY,
    name                VARCHAR(120) NOT NULL,
    location            VARCHAR(150),
    capacity_units      INT NOT NULL,
    current_stock_units INT DEFAULT 0
);

CREATE TABLE IF NOT EXISTS inventory (
    inventory_id  INT AUTO_INCREMENT PRIMARY KEY,
    product_id    INT NOT NULL,
    warehouse_id  INT NOT NULL,
    quantity      INT NOT NULL DEFAULT 0,
    last_updated  TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id)   REFERENCES products(product_id),
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(warehouse_id),
    UNIQUE KEY uq_product_warehouse (product_id, warehouse_id)
);

CREATE TABLE IF NOT EXISTS orders (
    order_id          INT AUTO_INCREMENT PRIMARY KEY,
    product_id        INT NOT NULL,
    supplier_id       INT NOT NULL,
    quantity          INT NOT NULL,
    order_date        DATE NOT NULL,
    expected_delivery DATE,
    actual_delivery   DATE,
    status            ENUM('pending','in_transit','delivered','cancelled') DEFAULT 'pending',
    total_cost        DECIMAL(12,2),
    FOREIGN KEY (product_id)  REFERENCES products(product_id),
    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
);

CREATE TABLE IF NOT EXISTS shipments (
    shipment_id     INT AUTO_INCREMENT PRIMARY KEY,
    order_id        INT NOT NULL,
    warehouse_id    INT NOT NULL,
    shipped_date    DATE,
    arrival_date    DATE,
    carrier         VARCHAR(80),
    tracking_number VARCHAR(80),
    status          ENUM('preparing','in_transit','arrived','delayed') DEFAULT 'preparing',
    FOREIGN KEY (order_id)     REFERENCES orders(order_id),
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(warehouse_id)
);
