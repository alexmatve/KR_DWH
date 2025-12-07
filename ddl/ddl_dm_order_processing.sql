CREATE TABLE dm_order_processing (
    order_id UInt32,
    order_type String,
    customer String,
    priority String,
    status String,
    
    total_operations UInt32,
    total_items UInt32,
    first_operation DateTime,
    last_operation DateTime
)
ENGINE = MergeTree
ORDER BY order_id;
