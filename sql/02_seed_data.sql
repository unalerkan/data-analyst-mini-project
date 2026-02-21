INSERT INTO customers (full_name, city) VALUES
('Ayse Kaya', 'Istanbul'),
('Mehmet Demir', 'Ankara'),
('Zeynep Acar', 'Izmir'),
('Ali Yildiz', 'Bursa')
ON CONFLICT DO NOTHING;

INSERT INTO orders (customer_id, order_date, amount) VALUES
(1, '2025-01-05', 1200.00),
(2, '2025-01-12', 800.00),
(1, '2025-02-03', 600.00),
(3, '2025-02-10', 1450.00),
(4, '2025-02-22', 500.00),
(2, '2025-03-01', 2300.00),
(3, '2025-03-11', 900.00),
(1, '2025-03-20', 400.00),
(4, '2025-04-02', 1100.00),
(2, '2025-04-09', 700.00)
ON CONFLICT DO NOTHING;
