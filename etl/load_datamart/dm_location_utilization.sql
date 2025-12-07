INSERT INTO dm_location_utilization
SELECT
    l.location_id,
    l.location_code,
    l.zone,
    l.location_type,
    sum(f.quantity) AS total_stock,
    count(p.fact_id) AS total_operations,
    avg(p.quantity) AS avg_operation_quantity
FROM dim_location l
LEFT JOIN fact_stock_levels f ON l.location_id = f.location_id
LEFT JOIN fact_order_processing p ON l.location_id = p.location_id
GROUP BY l.location_id, l.location_code, l.zone, l.location_type;

