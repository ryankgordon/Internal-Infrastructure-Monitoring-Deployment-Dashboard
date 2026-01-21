CREATE TABLE system_metrics (
    id INT AUTO_INCREMENT PRIMARY KEY,
    hostname VARCHAR(255),
    cpu_load FLOAT,
    memory_used INT,
    memory_total INT,
    disk_used VARCHAR(50),
    disk_total VARCHAR(50),
    disk_percent VARCHAR(10),
    uptime VARCHAR(20),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
-- Add timestamp column to the existing table
ALTER TABLE system_metrics
ADD COLUMN timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP;

);