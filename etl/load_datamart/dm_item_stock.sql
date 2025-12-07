INSERT INTO dm_item_stock
SELECT
    i.item_id,
    i.sku,
    i.name,
    i.category,
    sum(f.quantity) AS total_quantity,
    min(f.snapshot_time) AS first_snapshot,
    max(f.snapshot_time) AS last_snapshot
FROM dim_item i
LEFT JOIN fact_stock_levels f ON i.item_id = f.item_id
GROUP BY i.item_id, i.sku, i.name, i.category;