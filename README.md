# Field Service Performance

**Which service orders are late, what are they waiting on, and how much billing is held up?**

At the end of December 2026 there were 477 open orders, and 147 were past due. Waiting on parts was the biggest cause.

[**See the Live Report**](https://jayveemarcelo.com/work/field-service) on my site, along with how I built it.

![The Welcome page. 147 of 477 open orders are past due, and Phoenix is furthest behind, with 54% on time.](images/welcome.webp)

The data is generated. The company in it is invented, and no real customer or person is behind the numbers.

## What the Report Shows

- **69.2% of open orders are on time.** Phoenix is lowest at 54.1%, and the other four branches are at 74% or better.
- **96 late orders are waiting on a supplier or the customer.** Those need a different conversation from the 51 the team can move itself.
- **$5.17 million of finished work isn't billed yet.** $774,000 of it is on jobs that also have a late order.

![The Unbilled Work page. $5.17 million of finished work hasn't been billed, and $774,000 of it is on jobs with a late order.](images/unbilled-work.webp)

## What's Here

| Folder | What It Holds |
|---|---|
| `report/` | The Power BI project: nine pages, the data model, and every measure, saved as text files |
| `data/` | The CSV files behind the report, and the results of the checks |
| `sql/` | The same numbers worked out a second time in SQL |
| `dax/` | The three calculations worth reading first |

## The Data Model

Orders and Billing hold what happened. They share Branch and Job, which is how the report connects late work to unbilled work.

| Table | One Row Is | Rows |
|---|---|---:|
| Orders | A service order, open or finished | 22,518 |
| Billing | A line of the billing sheet | 1,039 |
| Job | A job, with its site and customer type | 1,401 |
| Branch | A branch | 5 |

Eight smaller tables describe the rest, such as the order type, the stage, and what a bill is waiting for.

## The Calculation Behind the Headline

```dax
Held Up by Late Orders =
CALCULATE ( [Unbilled Work], FILTER ( VALUES ( Job[JobKey] ), [Past Due] > 0 ) )
```

Joining orders to billing would repeat a job's dollars for every late order it has. This finds the jobs with a late order first, then adds up each job's unbilled work once.

Every type of work shares one set of pages. Repairs, inspections, and installations have goals of 7, 21, and 30 days, so past due means older than that order's own goal.

## How It Was Checked

I worked the numbers out again in SQL, and they match the report. The SQL works out lateness from the due date and doesn't rely on the report's column.

| Check | Expected | Actual |
|---|---:|---:|
| Late orders by branch against late orders by stage | 147 | 147 |
| Late orders from due dates against the report's aging groups | 147 | 147 |
| Unbilled work against work done minus work billed | $5,167,739.84 | $5,167,739.84 |
| Matched billing lines plus lines left out | 1,039 | 1,039 |
| Order count before and after joining every table | 22,518 | 22,518 |

## Try It

**The report:** download this repository, extract it, and open `report/Field Service Performance.pbip` in Power BI Desktop on Windows. Select Refresh once. The data is stored in the model, so there is nothing to connect.

**The SQL checks:**

```
pip install duckdb
python data/run.py
```

## Limitations

- It shows a method. It says nothing about a real company's operations.
- Open orders are counted as of December 28, 2026.
- Billing lines that couldn't be read or matched are counted and shown. They aren't guessed at.

## Rights

© 2026 Jayvee Marcelo. All rights reserved. You're welcome to download the files and look through them. Please ask me before you reuse or republish them.
