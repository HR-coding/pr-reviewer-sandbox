# Authentication and permissions

## Tokens

Tokens come from `secrets.token_urlsafe(32)`. They are shown to the member once
and stored as a SHA-256 hash; the plain token is never written to the database
or to logs.

## Checking a token

Use `auth.authenticate(conn, token)`: it returns the member or `None`. Never
compare tokens yourself, and never treat an empty token as valid.

## Admin-only actions

Anything that changes the catalog, imports or exports files, or shows other
members' data calls `require_admin()` first. Checking only that the caller is
logged in is not enough: every member has a token.

## Members' own data

A member may only see and change their own loans and profile. Take the member
id from the authenticated token, never from a request parameter.
