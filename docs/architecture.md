# Architecture

## Overview

The service is a plain Python package on top of SQLite. HTTP routing is done by
a thin adapter (not in this repository) that calls the handlers in
`library/api.py`; every handler receives the caller's token and returns a
status code and a JSON-ready body.

## Modules

- `db.py`: connection, schema, `transaction()`.
- `catalog.py`, `members.py`, `loans.py`: one table each, plain functions.
- `auth.py`: token hashing, `authenticate()`, `require_admin()`.
- `importer.py` / `exporter.py`: CSV files, always through `files.safe_path()`.
- `reports.py`: read-only queries for librarians.
- `timeutil.py`, `money.py`: the only places that create times and amounts.

## Clients

The web client (`web/`) and the CLI (`cli/`) only talk to the HTTP API; they
never read the database. Both must handle every error the API can return.
