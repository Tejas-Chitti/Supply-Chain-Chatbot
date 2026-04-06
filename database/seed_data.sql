USE supply_chain_db;

-- Suppliers
INSERT INTO suppliers (name, country, contact_email, lead_time_days, reliability_score) VALUES
('GlobalParts Inc.',       'USA',     'contact@globalparts.com',    5,  95.50),
('AsiaSource Ltd.',        'China',   'sales@asiasource.cn',        14, 88.00),
('EuroComponents GmbH',    'Germany', 'info@eurocomp.de',           10, 92.30),
('TechSupply Co.',         'Taiwan',  'orders@techsupply.tw',       12, 89.75),
('FastShip Logistics',     'India',   'dispatch@fastship.in',        7, 84.20),
('NorthAm Materials',      'Canada',  'orders@northam.ca',           6, 91.00),
('Pacific Traders',        'Japan',   'trade@pacificjp.co.jp',      15, 93.80),
('SouthAm Supply',         'Brazil',  'contato@southamsupply.br',   18, 79.50);

-- Products
INSERT INTO products (name, sku, category, unit_price, unit_of_measure) VALUES
('Industrial Bearings 6205',   'BRG-6205',  'Mechanical',  4.75,  'units'),
('Hydraulic Pump HX-200',      'HYD-HX200', 'Hydraulics', 320.00, 'units'),
('Steel Pipe 2-inch',          'STL-PIPE2', 'Raw Material', 18.50, 'meters'),
('Circuit Board CB-500',       'PCB-CB500', 'Electronics', 75.00,  'units'),
('Safety Valve SV-10',         'VLV-SV10',  'Safety',      55.00,  'units'),
('Conveyor Belt CB-1000',      'CNV-CB1000','Mechanical',  210.00, 'meters'),
('Gear Assembly GA-88',        'GR-GA88',   'Mechanical',  140.00, 'units'),
('Control Panel CP-3',         'ELC-CP3',   'Electronics', 580.00, 'units'),
('Lubricant Oil 20W-50',       'LUB-2050',  'Consumable',   12.00, 'liters'),
('Sensor Module SM-200',       'SEN-SM200', 'Electronics',  95.00, 'units'),
('Aluminum Sheet 4x8',         'ALU-SH48',  'Raw Material', 42.00, 'sheets'),
('Pneumatic Cylinder PC-75',   'PNM-PC75',  'Pneumatics',  185.00, 'units');

-- Warehouses
INSERT INTO warehouses (name, location, capacity_units, current_stock_units) VALUES
('East Hub',    'Newark, NJ, USA',       50000, 32400),
('West Hub',    'Los Angeles, CA, USA',  45000, 28900),
('Central Depot','Chicago, IL, USA',     60000, 41200),
('South Point', 'Houston, TX, USA',      35000, 19800),
('North Store', 'Toronto, Canada',       25000, 15600);

-- Inventory
INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES
(1,  1, 3200, '2026-03-28'), (1,  2, 1500, '2026-03-29'), (1,  3, 2800, '2026-03-30'),
(2,  1,  120, '2026-03-25'), (2,  3,   85, '2026-03-27'), (2,  4,   60, '2026-03-26'),
(3,  2, 4500, '2026-03-30'), (3,  3, 3100, '2026-04-01'), (3,  5, 1200, '2026-03-31'),
(4,  1,  650, '2026-04-02'), (4,  2,  430, '2026-04-01'), (4,  3,  720, '2026-03-29'),
(5,  1,  880, '2026-03-28'), (5,  4,  540, '2026-03-27'),
(6,  2,  310, '2026-04-01'), (6,  3,  275, '2026-03-30'),
(7,  1,  195, '2026-03-29'), (7,  3,  160, '2026-03-31'),
(8,  1,   72, '2026-04-02'), (8,  2,   55, '2026-03-30'),
(9,  1, 9800, '2026-04-03'), (9,  2, 7200, '2026-04-03'), (9,  3, 8500, '2026-04-02'),
(10, 1,  420, '2026-04-01'), (10, 3,  385, '2026-03-31'),
(11, 2, 1100, '2026-03-28'), (11, 4,  880, '2026-03-29'),
(12, 1,  230, '2026-03-30'), (12, 3,  195, '2026-04-01');

-- Orders
INSERT INTO orders (product_id, supplier_id, quantity, order_date, expected_delivery, actual_delivery, status, total_cost) VALUES
(2,  1,  50, '2026-01-10', '2026-01-15', '2026-01-14', 'delivered', 16000.00),
(4,  4, 200, '2026-01-12', '2026-01-24', '2026-01-25', 'delivered', 15000.00),
(1,  2, 500, '2026-01-20', '2026-02-03', '2026-02-05', 'delivered',  2375.00),
(8,  3,  30, '2026-02-01', '2026-02-11', '2026-02-10', 'delivered', 17400.00),
(3,  6, 800, '2026-02-05', '2026-02-11', '2026-02-13', 'delivered', 14800.00),
(9,  5,2000, '2026-02-10', '2026-02-17', '2026-02-17', 'delivered', 24000.00),
(7,  7, 100, '2026-02-15', '2026-03-01', '2026-03-03', 'delivered', 14000.00),
(5,  1, 300, '2026-02-20', '2026-02-25', '2026-02-24', 'delivered', 16500.00),
(11, 6, 400, '2026-03-01', '2026-03-07', '2026-03-08', 'delivered', 16800.00),
(12, 7,  80, '2026-03-05', '2026-03-20', '2026-03-22', 'delivered', 14800.00),
(4,  4, 150, '2026-03-10', '2026-03-22', NULL,          'in_transit',11250.00),
(2,  1,  40, '2026-03-12', '2026-03-17', NULL,          'in_transit',12800.00),
(10, 3, 200, '2026-03-15', '2026-03-25', NULL,          'in_transit',19000.00),
(6,  2, 100, '2026-03-18', '2026-04-01', NULL,          'in_transit',21000.00),
(1,  5,1000, '2026-03-20', '2026-03-27', NULL,          'in_transit', 4750.00),
(3,  6, 500, '2026-03-25', '2026-03-31', NULL,          'pending',    9250.00),
(8,  3,  20, '2026-03-28', '2026-04-07', NULL,          'pending',   11600.00),
(9,  5,3000, '2026-04-01', '2026-04-08', NULL,          'pending',   36000.00),
(7,  7,  50, '2026-04-02', '2026-04-17', NULL,          'pending',    7000.00),
(5,  1, 200, '2026-04-03', '2026-04-08', NULL,          'pending',   11000.00);

-- Shipments
INSERT INTO shipments (order_id, warehouse_id, shipped_date, arrival_date, carrier, tracking_number, status) VALUES
(1,  1, '2026-01-11', '2026-01-14', 'FedEx',  'FX1234567890', 'arrived'),
(2,  3, '2026-01-13', '2026-01-25', 'UPS',    'UP9876543210', 'arrived'),
(3,  2, '2026-01-21', '2026-02-05', 'DHL',    'DH1122334455', 'arrived'),
(4,  1, '2026-02-02', '2026-02-10', 'FedEx',  'FX2233445566', 'arrived'),
(5,  3, '2026-02-06', '2026-02-13', 'UPS',    'UP3344556677', 'arrived'),
(6,  2, '2026-02-11', '2026-02-17', 'DHL',    'DH4455667788', 'arrived'),
(7,  1, '2026-02-16', '2026-03-03', 'FedEx',  'FX5566778899', 'arrived'),
(8,  4, '2026-02-21', '2026-02-24', 'UPS',    'UP6677889900', 'arrived'),
(9,  5, '2026-03-02', '2026-03-08', 'DHL',    'DH7788990011', 'arrived'),
(10, 1, '2026-03-06', '2026-03-22', 'FedEx',  'FX8899001122', 'arrived'),
(11, 3, '2026-03-14', NULL,         'UPS',    'UP9900112233', 'in_transit'),
(12, 1, '2026-03-15', NULL,         'DHL',    'DH0011223344', 'in_transit'),
(13, 2, '2026-03-18', NULL,         'FedEx',  'FX1122334455', 'in_transit'),
(14, 3, '2026-03-22', NULL,         'UPS',    'UP2233445566', 'in_transit'),
(15, 4, '2026-03-23', NULL,         'DHL',    'DH3344556677', 'delayed');
