# Files: imports and exports

## Directories

Imports are read from `LIBRARY_IMPORT_DIR` and exports written to
`LIBRARY_EXPORT_DIR`. Nothing else on disk is read or written.

## File names from users

A file name from a request or a CSV row is untrusted. Build paths only with
`files.safe_path(base, name)`: it resolves the path and refuses anything outside
the directory (`../`, absolute paths, symlinks pointing out). Never join a
user-supplied name with `/` or `os.path.join` directly.

## CSV format

UTF-8, a header row, comma separated. Open files with `newline=""` as the `csv`
module requires. Validate every row before changing the database, so a bad file
imports nothing.

## Large files

Read imports row by row; refuse files over 10 MB.
