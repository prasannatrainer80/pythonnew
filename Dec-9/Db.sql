CREATE DATABASE IF NOT EXISTS attendance_db;

USE attendance_db;

-- STUDENTS TABLE

CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    class_name VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ATTENDANCE TABLE

CREATE TABLE IF NOT EXISTS attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    status ENUM('Present', 'Absent') NOT NULL,
    FOREIGN KEY (student_id)
        REFERENCES students(id)
        ON DELETE CASCADE,
    UNIQUE KEY unique_student_date
        (student_id, attendance_date)
);

-- INDEX FOR FASTER REPORTS

CREATE INDEX idx_attendance_date
ON attendance(attendance_date);

-- SAMPLE STUDENT RECORDS

INSERT INTO students (name, class_name)
VALUES
('Ravi', '5th'),
('Sita', '5th'),
('Kiran', '5th');

-- VERIFY STUDENT DATA

SELECT * FROM students;

-- VERIFY ATTENDANCE DATA

SELECT * FROM attendance;
