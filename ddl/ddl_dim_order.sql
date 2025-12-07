CREATE TABLE dim_order (
    order_id UInt32,
    order_type String,
    customer String,
    priority String,
    status String,
    created_at DateTime
)
ENGINE = MergeTree
PARTITION BY toDate(created_at)
ORDER BY (order_id, created_at);
