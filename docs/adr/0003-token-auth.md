# ADR 0003: Bearer tokens instead of sessions

## Status

Accepted.

## Context

Clients are a browser page and a CLI; no cookies are needed.

## Decision

Each member gets one random token at registration, sent as a bearer token.
Only its SHA-256 hash is stored.

## Consequences

A lost token means issuing a new one. Every handler must check the token and
the member's permissions itself.
