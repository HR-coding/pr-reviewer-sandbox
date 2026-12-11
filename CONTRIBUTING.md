# Contributing

Thanks for helping out. This page explains how changes get into `main`.

## Workflow

1. Branch from `main`; one topic per branch.
2. Keep pull requests small: under ~300 changed lines is easy to review.
3. Describe *why* the change is needed in the PR description, not only what it does.

## Tests

- Every bug fix comes with a test that fails before the fix and passes after it.
- New functions need tests for the normal case and the edges: empty input,
  a single element, and the boundaries of any window, range or index.
- Run the suite with `pytest` before opening a pull request.
- Tests must not touch the network or real databases; use an in-memory SQLite
  database (`sqlite3.connect(":memory:")`) for database code.

## Commit messages

Use the imperative mood (`Add median function`, not `Added median function`)
and keep the first line under 72 characters.
