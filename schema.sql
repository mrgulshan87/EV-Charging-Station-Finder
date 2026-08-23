CREATE DATABASE IF NOT EXISTS ev_charging_db;
USE ev_charging_db;

CREATE TABLE IF NOT EXISTS login (
  login_id INT(11) AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50) UNIQUE NOT NULL,
  password VARCHAR(100) NOT NULL,
  usertype VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS user (
  user_id INT(50) AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(50),
  email VARCHAR(50),
  user_type VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS user_profile (
  user_id INT(11) PRIMARY KEY,
  first_name VARCHAR(50),
  last_name VARCHAR(50),
  email VARCHAR(100),
  phone_no VARCHAR(20),
  address VARCHAR(200)
);

CREATE TABLE IF NOT EXISTS admin_charging_station_list (
  station_id INT(11) AUTO_INCREMENT PRIMARY KEY,
  station_name VARCHAR(50),
  address VARCHAR(100),
  city CHAR(20),
  charger_type CHAR(20),
  available_ports VARCHAR(50),
  status ENUM('Active','Under Maintenance','Out of Service') DEFAULT 'Active'
);

CREATE TABLE IF NOT EXISTS bookings (
  booking_id INT(50) AUTO_INCREMENT PRIMARY KEY,
  time_from TIME,
  time_to TIME,
  station_name VARCHAR(50),
  login_id INT(100),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  city VARCHAR(50),
  booking_date DATE,
  available_ports VARCHAR(11),
  FOREIGN KEY (login_id) REFERENCES login(login_id)
);

CREATE TABLE IF NOT EXISTS contact_us (
  sl_no INT(50) AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(50),
  email VARCHAR(50),
  feedback_date DATE,
  feedback VARCHAR(200)
);

-- seed admin login (username: admin / password: admin123, sha256 hashed below)
INSERT IGNORE INTO login (login_id, username, password, usertype)
VALUES (1, 'admin', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a', 'admin');

-- seed a few stations so Find Charger works out of the box
INSERT INTO admin_charging_station_list (station_name, address, city, charger_type, available_ports, status) VALUES
('ABC74 Charging Station', '123 Main St', 'Thiruvananthapuram', 'AC Level 1 Charging', 'A,B,D', 'Active'),
('XYZ78 Charging Station', '456 Elm St', 'Kollam', 'AC Level 2 Charging', 'A,B', 'Active'),
('ZC123 Charging Station', '789 Oak St', 'Pathanamthitta', 'DC Fast Charging', 'A,C', 'Active');

USE ev_charging_db;

DELETE FROM admin_charging_station_list
WHERE city IN ('Thiruvananthapuram', 'Kollam', 'Pathanamthitta');
