"""Settings read from the environment."""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    database_path: str
    import_dir: Path
    export_dir: Path
    loan_days: int = 14


def load_settings() -> Settings:
    return Settings(
        database_path=os.environ.get("LIBRARY_DB", "library.db"),
        import_dir=Path(os.environ.get("LIBRARY_IMPORT_DIR", "imports")),
        export_dir=Path(os.environ.get("LIBRARY_EXPORT_DIR", "exports")),
        loan_days=int(os.environ.get("LIBRARY_LOAN_DAYS", "14")),
    )
