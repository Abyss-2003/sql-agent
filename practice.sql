-- 1. All artist names
SELECT Name FROM artists;

-- 2. Customers from Canada
SELECT FirstName, LastName FROM customers WHERE Country = 'Canada';

-- 3. Five highest invoices
SELECT InvoiceId, BillingCountry, Total FROM invoices ORDER BY Total DESC LIMIT 5;

-- 4. Tracks starting with B
SELECT Name, UnitPrice FROM tracks WHERE Name LIKE 'B%';

-- 5. Tracks costing more than 0.99
SELECT Name, UnitPrice FROM tracks WHERE UnitPrice > 0.99;

-- 6. How many tracks are there
SELECT COUNT(*) AS total_tracks FROM tracks;

-- 7. Number of customers in each country
SELECT Country, COUNT(*) AS total_customers FROM customers GROUP BY Country;

-- 8. Average invoice total per billing country
SELECT BillingCountry, AVG(Total) AS avg_total FROM invoices GROUP BY BillingCountry;

-- 9. Top 3 countries by number of customers
SELECT Country, COUNT(*) AS total_customers
FROM customers
GROUP BY Country
ORDER BY total_customers DESC
LIMIT 3;

SELECT c.FirstName, c.LastName, SUM(i.Total) AS total_spent
FROM customers c
JOIN invoices i ON c.CustomerId = i.CustomerId
GROUP BY c.CustomerId
ORDER BY total_spent DESC
LIMIT 5;

SELECT al.Title, ar.Name
FROM albums al
JOIN artists ar ON al.ArtistId = ar.ArtistId
LIMIT 10;