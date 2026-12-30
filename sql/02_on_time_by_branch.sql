-- Which branch is furthest behind? Each order is held to its own type's goal.
SELECT branch,
       COUNT(*) AS open_orders,
       COUNT(CASE WHEN past_due THEN 1 END) AS past_due,
       COUNT(CASE WHEN NOT past_due THEN 1 END) / COUNT(*) AS on_time
FROM open_order
GROUP BY branch
ORDER BY on_time;
