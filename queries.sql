-- name: monthly_spend
SELECT SUBSTR(date, 1, 7) AS month, SUM(amount) AS total
FROM expenses GROUP BY SUBSTR(date, 1, 7) ORDER BY month;

-- name: category_share
SELECT category, SUM(amount) AS total,
       ROUND(100.0 * SUM(amount) / (SELECT SUM(amount) FROM expenses), 1) AS percent
FROM expenses GROUP BY category ORDER BY total DESC;

-- name: payment_methods
SELECT payment_method, COUNT(*) AS transactions, SUM(amount) AS total
FROM expenses GROUP BY payment_method ORDER BY total DESC;
