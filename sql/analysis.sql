USE weather_db;

-- 1. Average max temperature by city and month
SELECT city, month, ROUND(AVG(tmax),1) AS avg_tmax
FROM weather GROUP BY city, month ORDER BY city, month;

-- 2. Hot days (35C or above) per city per year
SELECT city, year, SUM(hot_day) AS hot_days
FROM weather GROUP BY city, year ORDER BY hot_days DESC;

-- 3. Top 3 rainiest cities for each month (window function)
SELECT * FROM (
  SELECT city, month, ROUND(SUM(rain_mm),1) AS total_rain,
         RANK() OVER (PARTITION BY month ORDER BY SUM(rain_mm) DESC) AS rnk
  FROM weather GROUP BY city, month
) t WHERE rnk <= 3 ORDER BY month, rnk;

-- 4. Month-over-month temperature change
WITH m AS (
  SELECT city, year, month, AVG(tmean) AS avg_t
  FROM weather GROUP BY city, year, month
)
SELECT city, year, month, ROUND(avg_t,1) AS avg_t,
       ROUND(avg_t - LAG(avg_t) OVER (PARTITION BY city ORDER BY year, month),2) AS change_vs_prev
FROM m;

-- 5. Heavy-rain days by city
SELECT city, SUM(heavy_rain_day) AS heavy_days
FROM weather GROUP BY city ORDER BY heavy_days DESC;

-- 6. Most variable climate (average daily temperature range)
SELECT city, ROUND(AVG(temp_range),1) AS avg_range
FROM weather GROUP BY city ORDER BY avg_range DESC;