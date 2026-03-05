CREATE DATABASE freight_analytics;

USE freight_analytics;

CREATE TABLE freight_raw (
    shipment_id VARCHAR(20),
    shipment_date DATE,
    delivery_date DATE,
    origin_city VARCHAR(50),
    destination_city VARCHAR(50),
    transport_mode VARCHAR(20),
    vehicle_type VARCHAR(50),
    cargo_type VARCHAR(50),
    carrier_name VARCHAR(100),
    weight_kg FLOAT,
    distance_km INT,
    rate_per_km FLOAT,
    freight_cost FLOAT,
    fuel_surcharge FLOAT,
    total_cost FLOAT,
    transit_days INT,
    delayed_flag INT,
    payment_terms VARCHAR(20)
);
SELECT COUNT(*) FROM freight_raw where shipment_id IS NULL;

CREATE TABLE freight_cleaned AS
SELECT *,
       (total_cost / weight_kg) AS cost_per_kg,
       DATEDIFF(delivery_date, shipment_date) AS actual_transit_days
FROM freight_raw;

SELECT SUM(total_cost) AS total_revenue
FROM freight_cleaned;

SELECT 
    (SUM(delayed_flag) / COUNT(*)) * 100 AS delay_percentage
FROM freight_cleaned;

SELECT transport_mode,
       SUM(total_cost) AS revenue
FROM freight_cleaned
GROUP BY transport_mode
ORDER BY revenue DESC;

SELECT carrier_name,
       SUM(total_cost) AS revenue
FROM freight_cleaned
GROUP BY carrier_name
ORDER BY revenue DESC
LIMIT 5;

SELECT origin_city, destination_city,
       AVG(total_cost) AS avg_cost
FROM freight_cleaned
GROUP BY origin_city, destination_city
ORDER BY avg_cost DESC;