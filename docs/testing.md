# Testing guide

## Layout

Service tests live in `tests/`, one file per module. Fixtures in
`tests/conftest.py` give an in-memory database (`conn`), a member and an admin.

## Time in tests

Never depend on the real clock. Functions that need the time take a `now`
argument; tests pass a fixed aware datetime such as `tests.conftest.NOW`.

## What to cover

The normal case, empty input, one element, and both sides of every boundary
(the last page, the due date itself, the fine cap). A bug fix starts with a
failing test.

## Web and CLI

JavaScript tests use `node:test` and a fake `fetch`. Go tests use
`net/http/httptest` servers; never call a real API from tests.
