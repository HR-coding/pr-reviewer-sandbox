# Code style

## Error handling

- Never use a bare `except:`. It also catches `KeyboardInterrupt` and
  `SystemExit`, and hides bugs. Catch the specific exceptions you expect,
  such as `except (OSError, ValueError):`.
- Don't silence an error by returning a default value: the caller can no longer
  tell "no data" from "the read failed". Let it propagate, or log it and re-raise.
- Close files and connections with `with` blocks.

## Logging

Use the `logging` module, not `print`. Log failures with `logger.exception`
inside an `except` block so the traceback is kept.

## Functions

Keep functions short and give them type hints. A function that both computes a
value and prints or writes it is two functions.

## Default arguments

Never use a mutable default (`def f(items=[])` or `={}`): the default object is
created once and shared by every call, so changes leak from one call into the
next. Use `None` and create the list inside the function.
