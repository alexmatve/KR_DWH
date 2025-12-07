CREATE TABLE dim_item (
    item_id UInt32,
    sku String,
    name String,
    category String,
    weight Float32,
    dimensions String
)
ENGINE = MergeTree
ORDER BY item_id;
