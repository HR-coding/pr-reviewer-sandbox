# Database guidelines

## Connections

Open connections with `library.db.connect()`: it turns on foreign keys and sets
`row_factory` so rows can be read by column name. Don't share one connection
between threads.

## Transactions

Wrap every write in `with transaction(conn):`. It commits when the block
succeeds and rolls back when it raises, so a failure never leaves half a change.
A read followed by a write that depends on it (check stock, then insert) must
happen inside one transaction; see [concurrency](concurrency.md).

## Writing queries

Pass every value as a `?` parameter, including numbers and values that "can't"
contain quotes. `UPDATE` and `DELETE` statements always have a `WHERE` clause
that names the rows by primary key; a statement meant to change one row checks
`cursor.rowcount`.

## Pagination

List endpoints page with `LIMIT ? OFFSET ?`. Page numbers are 1-based: page 1
starts at offset 0. Use `reports.page_bounds()` instead of computing offsets by
hand, and cap the page size at 100.

## Schema changes

Add columns with defaults; never rename or drop a column in the same release
that stops using it.
