# API reference

## Authentication

Send the member's token as `Authorization: Bearer <token>`. Tokens are issued
once at registration and stored only as a hash. A missing or unknown token is
`401`.

## Permissions

| Action | Who |
|---|---|
| Search the catalog | anyone |
| Borrow, return, list own loans | the member |
| Add, edit or remove books; import; reports; exports | admins only |

Every handler checks permissions itself, before doing any work. A member who is
logged in but not allowed is `403`, never `404`.

## Errors

Errors are JSON objects with an `error` message: `400` invalid input, `401` not
logged in, `403` not allowed, `404` not found, `409` conflict (no copies left).

## Pagination

`GET /books?page=N&size=M`: `page` starts at 1, `size` is at most 100.

## Endpoints

- `GET /books?q=TEXT`: search titles.
- `POST /books/{id}/loans`: borrow a copy.
- `GET /me/loans`: the caller's current loans.
- `POST /admin/books`, `DELETE /admin/books/{id}`: catalog changes.
- `GET /admin/reports/popular`, `GET /admin/exports/overdue`: reports.
