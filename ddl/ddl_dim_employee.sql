CREATE TABLE dim_employee (
    employee_id UInt32,
    full_name String,
    position String,
    shift String
)
ENGINE = MergeTree
ORDER BY employee_id;

