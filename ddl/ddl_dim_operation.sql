CREATE TABLE dim_operation (
    operation_id UInt32,
    operation_name String,
    operation_group String
)
ENGINE = MergeTree
ORDER BY operation_id;
