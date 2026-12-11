# Go CLI guidelines

## Errors

Check every error. Don't assign an error to `_` unless a comment says why it
can't matter. Wrap errors with context: `fmt.Errorf("decode %s: %w", path, err)`.

## HTTP requests

- Build requests with `http.NewRequestWithContext` so they can be cancelled.
- The `http.Client` must have a timeout; never use `http.Get` or
  `http.DefaultClient`, which have none.
- `defer resp.Body.Close()` right after checking the error from `Do`, or the
  connection leaks.
- Check `resp.StatusCode` before using the body.
- Limit how much of a body is read (`io.LimitReader`).

## Flags and output

Flags go through the `flag` package with defaults that work locally. Results go
to stdout, errors to stderr, and the exit code is non-zero on failure.
