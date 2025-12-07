CREATE TABLE dim_location (
    location_id UInt32,
    location_code String,
    zone String,
    capacity UInt32,
    location_type String
)
ENGINE = MergeTree
ORDER BY location_id;
