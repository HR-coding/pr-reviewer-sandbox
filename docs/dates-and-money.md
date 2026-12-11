# Dates and money

## Time zones

All times are timezone-aware UTC (`timeutil.utc_now()`), stored as ISO 8601
text with the offset. Never call `datetime.now()` or `datetime.utcnow()`: both
give naive datetimes that compare wrongly and fail against aware ones.

## Due dates

A loan is due `loan_days` (default 14) after it starts. Overdue means
`due_at < now`, both aware.

## Money

Amounts are `decimal.Decimal`, quantised to cents with `ROUND_HALF_UP` by
`money.to_money()`. Never use `float` for money: 0.1 + 0.2 is not 0.3, and
`round()` rounds half to even.

## Fines

0.25 per day late, counted in whole UTC calendar days, capped at 10.00. A book
returned on its due date owes nothing.
