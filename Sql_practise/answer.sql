-- Q1(A)
USE sql_practical_assessment;
SELECT ProductName, Price, Rating
FROM Products
WHERE Category IN ('Electronics', 'Fashion')
AND Price BETWEEN 3000 AND 60000
AND Rating > 4.2
AND Stock > 0
ORDER BY Rating DESC;

-- Q1(b)
USE sql_practical_assessment;
Select * from Products where Stock > 0 and Category<>'Furniture'
order by Price Desc limit 3;

-- Q1(c)
USE sql_practical_assessment;
select min(Price) as Minimumprice,max(Price) as MAximumprice,avg(Price) as Averageprice,
sum(Stock) as totalstock From Products where Category='Electronics' and Discount is not null;

-- Q1(d)
USE sql_practical_assessment;
select * from Products where (ProductName like 'S%' or ProductName  like '%Laptop')
and  Stock<>0;

-- Q1(e)
USE sql_practical_assessment;
UPDATE Products
SET Price = Price * 1.10
WHERE Category = 'Electronics'
AND Rating > 4.4
AND (Discount IS NULL OR Discount < 10);
Select * from Products;

-- Q1(f)
USE sql_practical_assessment;
DELETE FROM Products
WHERE Stock = 0
OR (Rating < 4.0 AND Price < 1500);

