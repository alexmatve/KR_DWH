CREATE TABLE dm_item_stock (
    item_id UInt32,
    sku String,
    name String,
    category String,
    
    total_quantity UInt32,
    first_snapshot DateTime,
    last_snapshot DateTime
)
ENGINE = MergeTree
ORDER BY item_id;
