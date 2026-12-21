Create database sql_practical_assessment;
USE sql_practical_assessment;

Create table Products(ProductID Int primary key,
    ProductName varchar(50),Category varchar(50),
    Price INT,Stock INT,Rating double(2,1),
    Discount int); 
    Describe Products;
Insert into Products Values(101,'Samsung phone','Electronics',25000,15,4.5,10);
Insert into Products values(102,'Nike shoes','Fashion',3500,25,4.2,15);
Insert into Products Values(103,'Apple phone','Electronics',75000,8,4.8,null);
INSERT INTO Products VALUES
(104, 'Puma T-Shirt', 'Fashion', 1200, 40, 3.9, 20),
(105, 'Dell Laptop', 'Electronics', 55000, 5, 4.6, 5),
(106, 'Wooden Chair', 'Furniture', 4500, 12, 4.1, NULL),
(107, 'Samsung TV', 'Electronics', 42000, 0, 4.3, 12),
(108, 'Office Table', 'Furniture', 8500, 10, 4.0, 8),
(109, 'Adidas Shoes', 'Fashion', 5000, 18, 4.7, 10),
(110, 'HP Laptop', 'Electronics', 48000, 7, 4.4, NULL);
Select * from Products;
----------------------------------------------------------------------------------------------


USE sql_practical_assessment;
CREATE TABLE Patients (
    PatientID INT PRIMARY KEY,
    PatientName VARCHAR(50),
    Age INT,
    Disease VARCHAR(50),
    BillAmount DECIMAL(10,2),
    Status VARCHAR(20),
    DischargeDate DATE
);
DESCRIBE Patients;
INSERT INTO Patients VALUES
(201, 'Arun', 25, 'Fever', 5000, 'Paid', '2026-12-10'),
(202, 'Priya', 45, 'Diabetes', 25000, 'Pending', NULL),
(203, 'Karthik', 60, 'Heart Disease', 85000, 'Pending', NULL),
(204, 'Divya', 32, 'Fever', 4500, 'Paid', '2026-12-12'),
(205, 'Ravi', 55, 'Diabetes', 35000, 'Paid', '2026-12-14'),
(206, 'Meena', 28, 'Asthma', 12000, 'Pending', NULL),
(207, 'Suresh', 65, 'Heart Disease', 95000, 'Paid', '2026-12-15'),
(208, 'Kavya', 19, 'Fever', 3000, 'Pending', NULL),
(209, 'Rajesh', 48, 'Asthma', 18000, 'Paid', '2026-12-16'),
(210, 'Anitha', 38, 'Diabetes', 28000, 'Pending', NULL);
SELECT * FROM Patients;
------------------------------------------------------------------------------------
USE sql_practical_assessment;
CREATE TABLE FoodOrders (
    OrderID INT PRIMARY KEY,
    CustomerName VARCHAR(50),
    Restaurant VARCHAR(50),
    Amount DECIMAL(10,2),
    DeliveryFee DECIMAL(10,2),
    Status VARCHAR(20),
    Rating DECIMAL(2,1)
);
DESCRIBE FoodOrders;
INSERT INTO FoodOrders VALUES
(301, 'Arun', 'Dominos', 850, 50, 'Delivered', 4.5),
(302, 'Priya', 'Pizza Hut', 1200, 40, 'Pending', 4.2),
(303, 'Karthik', 'KFC', 650, 30, 'Delivered', 4.0),
(304, 'Divya', 'Dominos', 950, 50, 'Cancelled', 3.8),
(305, 'Ravi', 'McDonalds', 450, 25, 'Delivered', 4.3),
(306, 'Meena', 'Pizza Hut', 1500, 40, 'Pending', 4.6),
(307, 'Suresh', 'KFC', 700, 30, 'Delivered', 4.1),
(308, 'Kavya', 'McDonalds', 550, 25, 'Cancelled', 3.9),
(309, 'Rajesh', 'Dominos', 1100, 50, 'Delivered', 4.7),
(310, 'Anitha', 'Pizza Hut', 800, 40, 'Pending', 4.0);
SELECT * FROM FoodOrders;

-------------------------------------------------------------------------------------------

USE sql_practical_assessment;
CREATE TABLE MovieBookings (
    BookingID INT PRIMARY KEY,
    MovieName VARCHAR(50),
    Genre VARCHAR(30),
    Tickets INT,
    TicketPrice DECIMAL(10,2),
    PaymentMode VARCHAR(20),
    Status VARCHAR(20),
    Rating DECIMAL(2,1)
);
DESCRIBE MovieBookings;
INSERT INTO MovieBookings VALUES
(401, 'Leo', 'Action', 2, 150, 'UPI', 'Confirmed', 4.5),
(402, 'Jailer', 'Action', 3, 180, 'Card', 'Confirmed', 4.2),
(403, '96', 'Romance', 2, 120, 'Cash', 'Cancelled', 4.8),
(404, 'Vikram', 'Action', 4, 200, 'UPI', 'Confirmed', 4.6),
(405, 'Love Today', 'Comedy', 2, 150, 'Card', 'Pending', 4.1),
(406, 'Master', 'Action', 3, 180, 'UPI', 'Confirmed', 4.3),
(407, 'Good Night', 'Romance', 2, 130, 'Cash', 'Confirmed', 4.4),
(408, 'Doctor', 'Comedy', 3, 160, 'Card', 'Cancelled', 4.0),
(409, 'Beast', 'Action', 2, 170, 'UPI', 'Pending', 3.9),
(410, 'Thiruchitrambalam', 'Romance', 2, 140, 'Cash', 'Confirmed', 4.7);
SELECT * FROM MovieBookings;


