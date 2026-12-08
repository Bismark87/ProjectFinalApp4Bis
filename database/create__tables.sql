

CREATE DATABASE IF NOT EXISTS expense_tracker;

USE expense_tracker;

CREATE TABLE IF NOT EXISTS categories (

    category_id INT AUTO_INCREMENT PRIMARY KEY,

    name VARCHAR(100) NOT NULL UNIQUE

);

CREATE TABLE IF NOT EXISTS expenses (

    expense_id INT AUTO_INCREMENT PRIMARY KEY,

    amount DECIMAL(10,2),

    description VARCHAR(255),

    expense_date DATE,

    category_id INT,

    FOREIGN KEY (category_id)
    REFERENCES categories(category_id)

);

INSERT IGNORE INTO categories (name) VALUES
('Food'),
('Transportation'),
('Housing'),
('Entertainment'),
('Shopping'),
('Other');