INSERT INTO dm_order_processing
SELECT
    o.order_id,
    o.order_type,
    o.customer,
    o.priority,
    o.status,
    count(f.fact_id) AS total_operations,
    sum(f.quantity) AS total_items,
    min(f.start_time) AS first_operation,
    max(f.end_time) AS last_operation
FROM dim_order o
LEFT JOIN fact_order_processing f ON o.order_id = f.order_id
GROUP BY o.order_id, o.order_type, o.customer, o.priority, o.status;
