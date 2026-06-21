CREATE DATABASE food_wastage_management;
USE food_wastage_management;

CREATE TABLE providers(
Provider_ID INT PRIMARY KEY,
Name VARCHAR(100),
Type VARCHAR(50),
Address VARCHAR(255),
City VARCHAR(100),
Contact VARCHAR(50)
);

CREATE TABLE receivers(
Receiver_ID INT PRIMARY KEY,
Name VARCHAR(100),
Type VARCHAR(50),
City VARCHAR(100),
Contact VARCHAR(50)
);

CREATE TABLE food_listings(
Food_ID INT PRIMARY KEY,
Food_Name VARCHAR(100),
Food_Type VARCHAR(50),
Quantity INT,
Expiry_Date DATE,
Provider_ID INT,
Location VARCHAR(100),
Meal_Type VARCHAR(50),

FOREIGN KEY(Provider_ID)
REFERENCES providers(Provider_ID)
);

CREATE TABLE claims(
Claim_ID INT PRIMARY KEY,
Food_ID INT,
Receiver_ID INT,
Status VARCHAR(50),

FOREIGN KEY(Food_ID)
REFERENCES food_listings(Food_ID),

FOREIGN KEY(Receiver_ID)
REFERENCES receivers(Receiver_ID)
);

SELECT COUNT(*) FROM claims;
SHOW CREATE TABLE claims;
DESCRIBE claims;
SELECT COUNT(*) AS Total_Claims
FROM claims;

DESCRIBE food_listings;
SELECT COUNT(*) AS Total_food_listings
FROM food_listings;

SELECT COUNT(*) AS Total_providers
FROM providers;
SELECT COUNT(*) AS Providers FROM providers;

SELECT COUNT(*) AS Receivers FROM receivers;
SELECT COUNT(*) AS Food_Listings FROM food_listings;
SELECT COUNT(*) AS Claims FROM claims;

-- ======================================
-- STREAMLIT DASHBOARD SQL QUERIES
-- ======================================
-- (Query 1 - Query 15)
-- Total providers by city  -- Query 1: City Wise Providers
SELECT City, COUNT(*) AS Total_Providers
FROM providers
GROUP BY City;

-- Total food available by type  -- Query 2: Food Type Wise Quantity
SELECT Food_Type, COUNT(*) AS Total_Food
FROM food_listings
GROUP BY Food_Type;

-- Pending claims
SELECT *
FROM claims
WHERE Status = 'Pending';

-- Providers By city 
SELECT City, COUNT(*) AS Total_Providers
FROM providers
GROUP BY City
ORDER BY Total_Providers DESC;

-- Recievers By city
SELECT City, COUNT(*) AS Total_Receivers
FROM receivers
GROUP BY City
ORDER BY Total_Receivers DESC;


-- City with Highest Food Listings -- Query 3: City Wise Food Availability
SELECT
Location,
COUNT(*) AS Total_Listings
FROM food_listings
GROUP BY Location
ORDER BY Total_Listings DESC;

-- : Provider Type Wise Food Contribution  -- Query 4: Provider Type Wise Food Contribution
SELECT
p.Type AS Provider_Type,
SUM(f.Quantity) AS Total_Quantity
FROM providers p
JOIN food_listings f
ON p.Provider_ID=f.Provider_ID
GROUP BY p.Type
ORDER BY Total_Quantity DESC;

-- Contact Information of Providers in a City
SELECT DISTINCT City
FROM providers
ORDER BY City;
SELECT Name,
       Address,
       Contact
FROM providers
WHERE City='Carlbury';

-- Query 5: Claim Status Analysis
SELECT
Status,
COUNT(*) AS Total_Claims
FROM claims
GROUP BY Status;

-- Receivers Who Claimed the Most Food  -- Query 6: Receiver Wise Food Claims
SELECT
r.Receiver_ID,
r.Name,
COUNT(c.Claim_ID) AS Total_Claims
FROM receivers r
JOIN claims c
ON r.Receiver_ID=c.Receiver_ID
GROUP BY r.Receiver_ID,r.Name
ORDER BY Total_Claims DESC;

-- Provider Wise Food Details  -- Query 7: Provider Wise Food Details
SELECT
p.Name AS Provider_Name,
p.Type AS Provider_Type,
f.Food_Name,
f.Food_Type,
f.Quantity,
f.Location
FROM providers p
JOIN food_listings f
ON p.Provider_ID=f.Provider_ID
ORDER BY f.Quantity DESC;

-- Query 8: Food Type Wise Claims  
SELECT
f.Food_Type,
COUNT(c.Claim_ID) AS Total_Claims
FROM food_listings f
JOIN claims c
ON f.Food_ID=c.Food_ID
GROUP BY f.Food_Type
ORDER BY Total_Claims DESC;

-- Total Quantity of Food Available
SELECT SUM(Quantity) AS Total_Food_Available
FROM food_listings;

-- Query 9   -- Query 9: City Wise Providers and Receivers
SELECT
    City,
    SUM(Total_Providers) AS Total_Providers,
    SUM(Total_Receivers) AS Total_Receivers
FROM
(
    SELECT
        City,
        COUNT(*) AS Total_Providers,
        0 AS Total_Receivers
    FROM providers
    GROUP BY City

    UNION ALL

    SELECT
        City,
        0 AS Total_Providers,
        COUNT(*) AS Total_Receivers
    FROM receivers
    GROUP BY City

) AS city_summary

GROUP BY City
ORDER BY Total_Providers DESC;

-- Query 10: Top 10 Food Items by Quantity
SELECT
Food_Name,
Food_Type,
SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY Food_Name, Food_Type
ORDER BY Total_Quantity DESC
LIMIT 10;

-- Query 11: Meal Type Wise Food Quantity
SELECT
Meal_Type,
SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY Meal_Type
ORDER BY Total_Quantity DESC;

-- Query 12: Top Food Providers by Listings
SELECT
p.Name AS Provider_Name,
p.Type AS Provider_Type,
COUNT(f.Food_ID) AS Total_Listings
FROM providers p
JOIN food_listings f
ON p.Provider_ID=f.Provider_ID
GROUP BY p.Name,p.Type
ORDER BY Total_Listings DESC
LIMIT 10;

-- Query 13: Receiver Wise Claimed Food Quantity
SELECT
r.Name AS Receiver_Name,
SUM(f.Quantity) AS Total_Claimed_Quantity
FROM receivers r
JOIN claims c
ON r.Receiver_ID=c.Receiver_ID
JOIN food_listings f
ON c.Food_ID=f.Food_ID
GROUP BY r.Name
ORDER BY Total_Claimed_Quantity DESC
LIMIT 10;

-- Query 14: Provider Type Wise Food Listings
SELECT
p.Type AS Provider_Type,
COUNT(f.Food_ID) AS Total_Food_Listings,
SUM(f.Quantity) AS Total_Quantity
FROM providers p
JOIN food_listings f
ON p.Provider_ID=f.Provider_ID
GROUP BY p.Type
ORDER BY Total_Quantity DESC;

-- Query 15: Food Claim Status Analysis
SELECT
f.Food_Name,
f.Food_Type,
c.Status,
COUNT(c.Claim_ID) AS Total_Claims
FROM food_listings f
JOIN claims c
ON f.Food_ID=c.Food_ID
GROUP BY
f.Food_Name,
f.Food_Type,
c.Status
ORDER BY Total_Claims DESC;


-- Most Common Food Types
SELECT
Food_Type,
COUNT(*) AS Total
FROM food_listings
GROUP BY Food_Type
ORDER BY Total DESC;

-- Food Claims for Each Food Item
SELECT
Food_ID,
COUNT(*) AS Total_Claims
FROM claims
GROUP BY Food_ID
ORDER BY Total_Claims DESC;

-- Provider with Highest Successful Claims
SELECT
p.Name,
COUNT(*) AS Successful_Claims
FROM providers p
JOIN food_listings f
ON p.Provider_ID=f.Provider_ID
JOIN claims c
ON f.Food_ID=c.Food_ID
WHERE c.Status='Completed'
GROUP BY p.Name
ORDER BY Successful_Claims DESC;

-- Claim Status Percentage
SELECT
Status,
ROUND(COUNT(*)*100/(SELECT COUNT(*) FROM claims),2)
AS Percentage
FROM claims
GROUP BY Status;

-- Average Quantity Claimed per Receiver
SELECT
r.Name,
AVG(f.Quantity) AS Average_Quantity
FROM receivers r
JOIN claims c
ON r.Receiver_ID=c.Receiver_ID
JOIN food_listings f
ON c.Food_ID=f.Food_ID
GROUP BY r.Name
ORDER BY Average_Quantity DESC;

-- Most Claimed Meal Type
SELECT
f.Meal_Type,
COUNT(*) AS Total_Claims
FROM food_listings f
JOIN claims c
ON f.Food_ID=c.Food_ID
GROUP BY f.Meal_Type
ORDER BY Total_Claims DESC;

-- Total Quantity Donated by Each Provider
SELECT
p.Name,
SUM(f.Quantity) AS Total_Donated
FROM providers p
JOIN food_listings f
ON p.Provider_ID=f.Provider_ID
GROUP BY p.Name
ORDER BY Total_Donated DESC;

-- Top 10 Providers by Donation
SELECT
p.Name,
SUM(f.Quantity) AS Total_Donated
FROM providers p
JOIN food_listings f
ON p.Provider_ID=f.Provider_ID
GROUP BY p.Name
ORDER BY Total_Donated DESC
LIMIT 10;

DESC food_listings;
SELECT *
FROM food_listings
ORDER BY Food_ID DESC
LIMIT 5;

SELECT * 
FROM food_listings
ORDER BY Food_ID DESC
LIMIT 5;

SELECT *
FROM food_listings
LIMIT 5;

SELECT *
FROM food_listings
WHERE Food_ID = 1001;

DESC providers;

-- EDA Chart Supporting Queries (Query 16 - Query 30)
-- QUERY 16 Provider Type Distribution
-- Univariate Analysis 
SELECT
Type AS Provider_Type,
COUNT(*) AS Total_Providers
FROM providers
GROUP BY Type;

-- Query 17 Receiver Type Distribution
SELECT
Type AS Receiver_Type,
COUNT(*) AS Total_Receivers
FROM receivers
GROUP BY Type;

-- Query 18 Food Type Distribution
SELECT
Food_Type,
COUNT(*) AS Total_Food
FROM food_listings
GROUP BY Food_Type;

-- Query 19 Meal Type Distribution
SELECT
Meal_Type,
COUNT(*) AS Total_Meals
FROM food_listings
GROUP BY Meal_Type;

-- Query 20 Claim Status Distribution
SELECT
Status,
COUNT(*) AS Total_Claims
FROM claims
GROUP BY Status;

-- Bivariate Analysis 
-- Query 21 Provider Type vs Food Quantity
SELECT
p.Type AS Provider_Type,
SUM(f.Quantity) AS Total_Quantity
FROM providers p
JOIN food_listings f
ON p.Provider_ID=f.Provider_ID
GROUP BY p.Type;

-- Query 22 Food Type vs Quantity
SELECT
Food_Type,
SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY Food_Type;

-- Query 23 Meal Type vs Quantity
SELECT
Meal_Type,
SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY Meal_Type;

-- Query 24 City vs Quantity
SELECT
Location AS City,
SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY Location;

-- Query 25 Provider Type vs Meal Type vs Quantity
SELECT
Provider_Type,
Meal_Type,
SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY
Provider_Type,
Meal_Type;

-- Multivariate Analysis 
-- Query 26 Correlation Heatmap
SELECT
Food_ID,
Quantity,
Provider_ID
FROM food_listings;

-- Query 27 Food Category Treemap
SELECT
Food_Type,
Meal_Type,
SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY
Food_Type,
Meal_Type;

-- Query 28 Provider Type and Food Type Sunburst
SELECT
Provider_Type,
Food_Type,
SUM(Quantity) AS Total_Quantity
FROM food_listings
GROUP BY
Provider_Type,
Food_Type;

-- Query 29 Provider vs Food Category Analysis
SELECT
p.Type AS Provider_Type,
f.Food_Type,
SUM(f.Quantity) AS Total_Quantity
FROM providers p
JOIN food_listings f
ON p.Provider_ID=f.Provider_ID
GROUP BY
p.Type,
f.Food_Type;

-- Query 30 Expiry Date / Food Availability Analysis
SELECT
Food_Name,
Expiry_Date,
Quantity,
Meal_Type
FROM food_listings;