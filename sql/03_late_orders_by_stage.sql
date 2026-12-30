-- What are late orders waiting on, and who can move them?
SELECT stage, who_can_move_it, COUNT(*) AS late_orders
FROM open_order
WHERE past_due
GROUP BY stage, who_can_move_it
ORDER BY late_orders DESC;
