# Library service

A small book-lending service: a catalog of books, members with API tokens,
loans with due dates and fines, CSV import and export, and reports for
librarians. Python (standard library only) for the service, a JavaScript web
client in `web/`, and a Go command-line client in `cli/`.

## Layout

- `library/`: the service (database, catalog, members, loans, reports, API handlers)
- `tests/`: pytest suite for the service
- `web/`: browser client (ES modules, tested with `node --test`)
- `cli/`: Go terminal client
- `docs/`: guidelines, architecture and decision records

## Running the tests

```sh
pytest                      # service
(cd web && npm test)        # web client
(cd cli && go test ./...)   # CLI
```

See [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.
