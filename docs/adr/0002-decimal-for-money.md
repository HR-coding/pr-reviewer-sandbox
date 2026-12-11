# ADR 0002: Decimal for money

## Status

Accepted.

## Context

Fines are small amounts added up over many days; floating point gives results
like 0.30000000000000004 and rounds half to even.

## Decision

All amounts are `Decimal`, rounded half-up to cents in one place (`money.py`).
The API sends amounts as strings.

## Consequences

Code must not mix `float` and `Decimal`.
