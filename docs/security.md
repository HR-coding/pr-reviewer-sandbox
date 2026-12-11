# Security guidelines

## SQL queries

Never build SQL by formatting values into the query string (f-strings, `%`,
`.format()` or `+`). A value such as `x' OR '1'='1` changes the meaning of the
query. Always pass values as parameters and let the driver quote them:

```python
# Bad
conn.execute(f"SELECT * FROM users WHERE name = '{name}'")

# Good
conn.execute("SELECT * FROM users WHERE name = ?", (name,))
```

Table and column names can't be parameters; if they must vary, choose them
from a fixed allowlist in code.

## Secrets

Never commit tokens, passwords or API keys. Read them from environment
variables, and never log them, not even at debug level.

## Input validation

Validate data from outside the program (files, HTTP requests, command-line
arguments) where it enters: check types, ranges and lengths, and reject what
doesn't fit instead of trying to repair it.
