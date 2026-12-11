# Release process

## Versioning

Semantic versioning: breaking API changes bump the major version.

## Cutting a release

1. Update `CHANGELOG.md` and the version in `pyproject.toml` and `web/package.json`.
2. Tag the commit `vX.Y.Z` and push the tag.
3. Announce the release in the team channel.

## Hotfixes

Branch from the release tag, fix, tag a patch version, and merge back to `main`.
