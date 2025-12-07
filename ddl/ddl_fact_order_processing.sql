CREATE TABLE fact_order_processing (
    fact_id UInt32,
    order_id UInt32,
    item_id UInt32,
    employee_id UInt32,
    operation_id UInt32,
    location_id UInt32,
    quantity UInt32,
    start_time DateTime,
    end_time DateTime
)
ENGINE = MergeTree
PARTITION BY toDate(start_time)
ORDER BY (order_id, start_time, fact_id);
