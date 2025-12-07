CREATE TABLE dm_location_utilization (
    location_id UInt32,
    location_code String,
    zone String,
    location_type String,
    
    total_stock UInt32,
    total_operations UInt32,
    avg_operation_quantity Float32
)
ENGINE = MergeTree
ORDER BY location_id;