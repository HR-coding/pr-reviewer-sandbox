# Performance

## Queries in loops

Don't run one query per item in a loop (the N+1 problem); fetch the rows in one
query with `IN (...)` or a `JOIN`.

## Indexes

Columns used in `WHERE` or `JOIN` on large tables need an index. `loans` is
indexed by `member_id` and `book_id`.

## Result sizes

Every list query has a `LIMIT`; page sizes are capped at 100.
