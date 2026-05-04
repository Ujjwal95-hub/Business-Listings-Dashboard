CREATE DATABASE business_dashboard;
USE business_dashboard;


CREATE TABLE listing_master (
    id INT auto_increment PRIMARY KEY,
    business_name VARCHAR(255) NOT NULL,
    category VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL,
    address TEXT,
    phone_number VARCHAR(20),
    source VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- It is for testing purpose
INSERT INTO listing_master 
(business_name, category, city, address, phone_number, source)
VALUES
('ABC Restaurant', 'Restaurant', 'New York', '123 Main St', '555-1234', 'JustDial'),
('XYZ Cafe', 'Cafe', 'Los Angeles', '456 Elm St', '555-5678', 'JustDial'),
('PQR Bookstore', 'Bookstore', 'Chicago', '789 Oak St', '555-9012', 'JustDial');

DROP Table listing_master;
SELECT id, business_name, category, created_at FROM listing_master;