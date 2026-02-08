-- EDA

SELECT COUNT(*) AS total_rows
FROM cafe_sales_cleaned; 

SELECT 
    MIN(transaction_date) AS start_date,
    MAX(transaction_date) AS end_date
FROM cafe_sales_cleaned;

SELECT
    SUM(transaction_id IS NULL) AS null_transaction_id,
    SUM(item IS NULL) AS null_item,
    SUM(quantity IS NULL) AS null_quantity,
    SUM(price_per_unit IS NULL) AS null_price,
    SUM(total_spent IS NULL) AS null_total,
    SUM(payment_method IS NULL) AS null_payment,
    SUM(location IS NULL) AS null_location,
    SUM(transaction_date IS NULL) AS null_date
FROM cafe_sales_cleaned; 

-- Quantity Distribution 

SELECT 
    MIN(quantity),
    MAX(quantity),
    AVG(quantity) ,transaction_date as `Date`
FROM cafe_sales_cleaned
group by transaction_date
order by transaction_date ;

-- price distribution

SELECT
    MIN(price_per_unit),
    MAX(price_per_unit),
    AVG(price_per_unit)
FROM cafe_sales_cleaned;

-- order value distribution 

SELECT
    MIN(total_spent),
    MAX(total_spent),
    AVG(total_spent)
FROM cafe_sales_cleaned;

-- CATEGORIAL EDA

-- items sold

SELECT item, COUNT(*) AS items_sold
FROM cafe_sales_cleaned
GROUP BY item
ORDER BY items_sold DESC;

-- payment method 

SELECT payment_method, COUNT(*) AS transactions
FROM cafe_sales_cleaned
GROUP BY payment_method;

-- location distribtion 

SELECT location, COUNT(*) AS transactions
FROM cafe_sales_cleaned
GROUP BY location; 

-- Time Based EDA

-- Daily sales trends

SELECT location, COUNT(*) AS transactions
FROM cafe_sales_cleaned
GROUP BY location;

-- Weekday sales trends

SELECT DAYNAME(transaction_date) AS weekday,
       SUM(total_spent) AS revenue
FROM cafe_sales_cleaned
GROUP BY weekday
ORDER BY revenue DESC;

-- TOP 5 REVENUE ITEMS

SELECT item,
       SUM(total_spent) AS revenue
FROM cafe_sales_cleaned
GROUP BY item
ORDER BY revenue DESC
LIMIT 5;

-- Top location by revenue 

SELECT location,
       SUM(total_spent) AS revenue
FROM cafe_sales_cleaned
GROUP BY location
ORDER BY revenue DESC;

