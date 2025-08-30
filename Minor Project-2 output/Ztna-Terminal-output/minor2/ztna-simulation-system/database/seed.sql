-- SQL commands to seed the database with initial data

-- Insert initial users
INSERT INTO users (username, password, role) VALUES
('admin', 'admin_password', 'admin'),
('user1', 'user1_password', 'user');

-- Insert initial policies
INSERT INTO policies (name, description, rules) VALUES
('Default Policy', 'This is the default security policy.', '{"rule1": "allow", "rule2": "deny"}');

-- Insert initial devices
INSERT INTO devices (name, ip_address, status) VALUES
('Device 1', '192.168.1.10', 'active'),
('Device 2', '192.168.1.11', 'inactive');

-- Insert initial activity logs
INSERT INTO activity_log (user_id, action, timestamp) VALUES
(1, 'Created initial users', NOW()),
(1, 'Added default policy', NOW()),
(1, 'Registered Device 1', NOW()),
(1, 'Registered Device 2', NOW());