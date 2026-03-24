-- Total Revenue by Region
SELECT Region, SUM(Revenue) as Total_Revenue
FROM sales_data
GROUP BY Region;

-- Top 5 Products
SELECT Product, SUM(Revenue) as Revenue
FROM sales_data
GROUP BY Product
ORDER BY Revenue DESC
LIMIT 5;

-- Monthly Revenue
SELECT strftime('%Y-%m', "Order Date") as Month, SUM(Revenue)
FROM sales_data
GROUP BY Month;