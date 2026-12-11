# Concurrency

## SQLite and threads

One connection per thread. SQLite allows one writer at a time; long write
transactions block everybody else, so keep them short.

## Check-then-act

Code that reads a value and then writes based on it (are copies left? then
create the loan) must do both inside one `BEGIN IMMEDIATE` transaction.
Otherwise two requests can both see the last copy and both borrow it.

## Shared state in Python

Module-level mutable objects (lists, dicts, caches) are shared by every request.
Don't mutate them per request.
