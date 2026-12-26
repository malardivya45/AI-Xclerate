
-- Create database
CREATE DATABASE IF NOT EXISTS personal_diary;

-- Select database
USE personal_diary;

-- Create diary entries table
CREATE TABLE IF NOT EXISTS diary_entries (
    id INT AUTO_INCREMENT PRIMARY KEY,
    entry_date VARCHAR(10) NOT NULL,
    title VARCHAR(200) NOT NULL,
    mood VARCHAR(30) NOT NULL,
    diary_text TEXT NOT NULL
);

-- Create settings table
CREATE TABLE IF NOT EXISTS diary_settings (
    id INT PRIMARY KEY,
    password VARCHAR(255) NOT NULL,
    shift INT NOT NULL
);

-- Display tables
show tables;
