CREATE TABLE fact_stock_levels (
    snapshot_id UInt32,
    item_id UInt32,
    location_id UInt32,
    quantity UInt32,
    snapshot_time DateTime
)
ENGINE = MergeTree
PARTITION BY toDate(snapshot_time)
ORDER BY (item_id, location_id, snapshot_time);
