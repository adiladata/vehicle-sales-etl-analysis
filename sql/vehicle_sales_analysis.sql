USE VehicleSalesDB;
Go

-- 1.Preview Data
SELECT TOP 5 *
FROM clean_car_prices;

-- 2. rows counts
SELECT COUNT(*) AS total_rows
FROM clean_car_prices;

-- 3. Schema check

SELECT 
    COLUMN_NAME,
    DATA_TYPE,
    CHARACTER_MAXIMUM_LENGTH
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'clean_car_prices'
ORDER BY ORDINAL_POSITION;

-- 4. Sales Analaysis - Top 10 brands by number of sales

SELECT TOP 10
    make,
    COUNT(*) AS total_sales
FROM clean_car_prices
GROUP BY make
ORDER BY total_sales DESC;

-- 5. Price analysis 
-- Average selling price by brand

SELECT TOP 10
    make,
    COUNT(*) AS total_sales,
    AVG(sellingprice) AS avg_selling_price
FROM clean_car_prices
GROUP BY make
ORDER BY avg_selling_price DESC;

-- Average selling price by vehicle type

SELECT
    body,
    COUNT(*) AS total_sales,
    AVG(sellingprice) AS avg_price
FROM clean_car_prices
GROUP BY body
ORDER BY avg_price DESC;

-- Sales trend by year

SELECT
    sale_year,
    sale_month
    COUNT(*) AS total_sales
FROM clean_car_prices
GROUP BY sale_year, sale_month
ORDER BY sale_year, sale_month;

-- Sales distribution by state

SELECT
    location_name,
    COUNT(*) AS total_sales
FROM clean_car_prices
GROUP BY location_name
ORDER BY total_sales DESC;

-- Difference between market value and actual selling price

SELECT TOP 10
    make,
    model,
    year, 
    mmr,
    sellingprice,
    (sellingprice - mmr) AS price_difference
FROM clean_car_prices
WHERE mmr IS NOT NULL
ORDER BY price_difference DESC;

-- Average difference between MMR and selling price

SELECT
    AVG(sellingprice - mmr) AS avg_price_difference
FROM clean_car_prices
WHERE mmr IS NOT NULL;

-- Transmission type distribution

SELECT
    transmission,
    COUNT(*) AS total_sales
FROM clean_car_prices
GROUP BY transmission
ORDER BY total_sales DESC;

-- 6. Date validation - Unique sale years
SELECT DISTINCT sale_year
FROM clean_car_prices
ORDER BY sale_year;





