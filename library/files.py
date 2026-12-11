"""Paths for imports and exports: always inside their configured directory."""

from pathlib import Path


def safe_path(base: Path, name: str) -> Path:
    """`base / name`, refusing any name that would end up outside `base` (.., absolute paths, symlinks)."""
    root = base.resolve()
    path = (root / name).resolve()
    if not path.is_relative_to(root) or path == root:
        raise ValueError(f"{name!r} is not a file inside {base}")
    return path
