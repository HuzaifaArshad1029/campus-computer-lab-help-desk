-- Query 1: Which devices need repair?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair'
ORDER BY device_id;

-- Query 2: How many devices are recorded under each status?
SELECT status, COUNT(*) AS total_devices
FROM devices
GROUP BY status
ORDER BY status;

-- Query 3: Which devices are currently active?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Active'
ORDER BY assigned_to;
