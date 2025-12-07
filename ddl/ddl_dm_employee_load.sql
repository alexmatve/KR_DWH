CREATE TABLE dm_employee_load (
    employee_id UInt32,
    full_name String,
    position String,
    shift String,
    
    tasks_total UInt32,
    total_quantity UInt32,
    avg_task_duration Float32,
    priority_tasks UInt32
)
ENGINE = MergeTree
ORDER BY employee_id;