INSERT INTO dm_employee_load
SELECT
    e.employee_id,
    e.full_name,
    e.position,
    e.shift,

    count(f.fact_id) AS tasks_total,
    sum(f.quantity) AS total_quantity,
    avg(dateDiff('minute', f.start_time, f.end_time)) AS avg_task_duration,
    sumIf(1, o.operation_group = 'Приоритетные') AS priority_tasks
FROM dim_employee e
LEFT JOIN fact_order_processing f ON e.employee_id = f.employee_id
LEFT JOIN dim_operation o ON f.operation_id = o.operation_id
GROUP BY e.employee_id, e.full_name, e.position, e.shift;
