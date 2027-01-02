CREATE DATABASE employeedb;

USE employeedb;

CREATE TABLE department (
    dept_id INT PRIMARY KEY AUTO_INCREMENT,
    dept_name VARCHAR(100) NOT NULL
);

CREATE TABLE employee (
    emp_id INT PRIMARY KEY AUTO_INCREMENT,
    emp_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    salary DECIMAL(10,2),
    dept_id INT,
    FOREIGN KEY (dept_id)
    REFERENCES department(dept_id)
);

INSERT INTO department(dept_name)
VALUES
('Development'),
('Testing'),
('HR');

INSERT INTO employee
(emp_name,email,salary,dept_id)
VALUES
('Ravi','ravi@gmail.com',45000,1),
('Priya','priya@gmail.com',50000,2),
('Kiran','kiran@gmail.com',40000,1);