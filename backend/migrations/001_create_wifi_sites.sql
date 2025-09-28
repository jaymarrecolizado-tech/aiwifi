CREATE TABLE IF NOT EXISTS wifi_sites (
  id INT AUTO_INCREMENT PRIMARY KEY,
  site_id VARCHAR(255) NOT NULL UNIQUE,
  site_name VARCHAR(255) NULL,
  latitude DECIMAL(10,6) NULL,
  longitude DECIMAL(10,6) NULL,
  status VARCHAR(50) NULL,
  last_checked DATETIME NULL,
  extra_data JSON NULL,
  INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;