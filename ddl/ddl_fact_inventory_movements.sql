CREATE TABLE fact_inventory_movements (
    movement_id UInt32,
    item_id UInt32,
    from_location_id UInt32,
    to_location_id UInt32,
    quantity UInt32,
    movement_time DateTime
)
ENGINE = MergeTree
PARTITION BY toDate(movement_time)
ORDER BY (item_id, movement_time, movement_id);
