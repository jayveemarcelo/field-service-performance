-- How much finished work isn't billed, and how much of it is on jobs with a late order?
-- The late jobs are listed once each first. Joining straight to orders would
-- repeat a job's dollars for every late order it has.
WITH late_job AS (
  SELECT DISTINCT job_key FROM open_order WHERE past_due
)
SELECT SUM(b.unbilled) AS unbilled,
       SUM(CASE WHEN b.billing_step = 'Ready to Invoice' THEN b.unbilled ELSE 0 END) AS ready_to_invoice,
       SUM(CASE WHEN l.job_key IS NOT NULL THEN b.unbilled ELSE 0 END) AS held_up_by_late_orders
FROM matched_billing b
LEFT JOIN late_job l ON l.job_key = b.job_key;
