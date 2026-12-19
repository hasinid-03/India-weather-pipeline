# India metro weather analytics

An end-to-end pipeline that pulls daily weather data for 10 Indian cities, cleans it with Python, stores it in MySQL, and presents it in a Power BI dashboard.

![Dashboard](dashboard/page1.png)

## Business question
Which Indian metros face the highest heat and heavy-rain risk, and when should retail or logistics teams plan around it?

## Data
- Source: Open-Meteo historical weather API (free, no key)
- Cities: Chennai, Mumbai, Delhi, Bengaluru, Hyderabad, Kolkata, Pune, Ahmedabad, Jaipur, Kochi
- Period: Jan 2024 to Nov 2026, rows after daily records after cleaning

## Method
1. `src/fetch.py` pulls daily temperature, rainfall and wind data for each city
2. `src/clean.py` renames columns, parses dates, removes duplicates and impossible values, fills missing rainfall with 0, and adds flags
3. `src/load.py` loads the clean table into MySQL
4. `sql/analysis.sql` holds 6 analysis queries, including window functions (RANK, LAG)
5. A Power BI dashboard reads the MySQL table

Definitions I chose: a hot day is a maximum temperature of 35°C or above; a heavy-rain day is 64.5 mm of rain or more.

## Key findings
- Ahmedabad had the most hot days (385), ahead of Chennai (285), Delhi (280) and Jaipur (265); hot days peak in April and May
- Rain is concentrated in July, August and June; Kochi has the highest total rainfall (9,160 mm) but Mumbai has the most heavy-rain days (19)
- Jaipur, Delhi, Pune and Ahmedabad have the biggest daily temperature swings (10.5 to 10.7°C); Kochi is the most stable (5.6°C)

## Recommendations
1. Heat planning: cooling-product stock and outdoor delivery limits in Ahmedabad, Chennai, Delhi and Jaipur from April to June
2. Rain disruption: expect delivery delays in Mumbai and Kochi from June to September, with Mumbai the highest risk for sudden downpours
3. Forecasting: use shorter forecast windows for Jaipur, Delhi and Pune, where daily temperatures swing the most

## Limitations
- Only 3 years of data, and December has only 2 years
- The hot and heavy-rain thresholds are my own choices
- Weather alone does not explain demand

## How to run
1. Install: `pip install -r requirements.txt`
2. Create a MySQL database named `weather_db`
3. Set your MySQL password as an environment variable named `DB_PASSWORD`
4. Run `python src/fetch.py`, then `python src/clean.py`, then `python src/load.py`
5. Run the queries in `sql/analysis.sql`
6. Open `dashboard/weather_dashboard.pbix` in Power BI Desktop

## Tools
Python (pandas, requests, SQLAlchemy), MySQL, Power BI