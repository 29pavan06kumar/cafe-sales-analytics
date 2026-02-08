-- VIEWS

-- Daily sales view 

CREATE OR REPLACE VIEW v_daily_sales AS
SELECT
    transaction_date,
    SUM(total_spent) AS daily_revenue,
    COUNT(*) AS transactions
FROM cafe_sales_cleaned
GROUP BY transaction_date;

-- Item performance view 

CREATE OR REPLACE VIEW v_item_performance AS
SELECT
    item,
    SUM(quantity) AS total_units_sold,
    SUM(total_spent) AS total_revenue
FROM cafe_sales_cleaned
GROUP BY item;

-- Location performance view 

CREATE OR REPLACE VIEW v_location_performance AS
SELECT
    location,
    COUNT(*) AS transactions,
    SUM(total_spent) AS revenue
FROM cafe_sales_cleaned
GROUP BY location;

-- Payment method view 

CREATE OR REPLACE VIEW v_payment_method AS
SELECT
    payment_method,
    COUNT(*) AS transactions,
    SUM(total_spent) AS revenue
FROM cafe_sales_cleaned
GROUP BY payment_method;

-- Weekday sales view

CREATE OR REPLACE VIEW v_weekday_sales AS
SELECT
     coalesce(DAYNAME(transaction_date) , 'unknown' )AS weekday,
    CASE DAYNAME(transaction_date)
        WHEN 'Monday' THEN 1
        WHEN 'Tuesday' THEN 2
        WHEN 'Wednesday' THEN 3
        WHEN 'Thursday' THEN 4
        WHEN 'Friday' THEN 5
        WHEN 'Saturday' THEN 6
        WHEN 'Sunday' THEN 7
        ELSE 8
    END AS weekday_order,
    SUM(total_spent) AS revenue
FROM cafe_sales_cleaned
GROUP BY weekday, weekday_order ,  weekday
order by weekday_order;

SHOW FUll tables where Table_type = 'view';

