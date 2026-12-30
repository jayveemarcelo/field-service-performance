-- Open orders on December 28, 2026. Canceled orders and orders on hold are left out.
-- Lateness is worked out from the due date here, not read from the report's column.
CREATE OR REPLACE VIEW open_order AS
SELECT o."Order" AS order_number, o."JobKey" AS job_key,
       b."Branch" AS branch, t."Order Type" AS order_type,
       s."Stage" AS stage, s."Who Can Move It" AS who_can_move_it,
       o."TeamKey" AS team_key, o."Opened" AS opened, o."Due" AS due,
       o."Due" < DATE '2026-12-28' AS past_due
FROM orders o
JOIN branch b USING ("BranchKey")
JOIN order_type t USING ("TypeKey")
JOIN stage s USING ("StageKey")
WHERE s."Stage" NOT IN ('Completed', 'On Hold', 'Canceled');

-- Billing lines that match exactly one job in the service system.
CREATE OR REPLACE VIEW matched_billing AS
SELECT i."JobKey" AS job_key, p."Billing Step" AS billing_step,
       p."Who Acts Next" AS who_acts_next, i."Unbilled" AS unbilled
FROM billing i
JOIN billing_step p USING ("StepKey")
JOIN billing_match m USING ("ResultKey")
WHERE m."Billing Match" = 'Matched';
