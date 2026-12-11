# ADR 0001: Use SQLite

## Status

Accepted.

## Context

One small library, one server, a few thousand books and members.

## Decision

Store everything in a single SQLite file, accessed through the standard
`sqlite3` module.

## Consequences

No database server to run. One writer at a time: write transactions must stay
short. Moving to PostgreSQL later means replacing `db.py` and the `?`
placeholders.
