import json
from collections.abc import Sequence
from pathlib import Path
from typing import Final

from models import Session

SESSIONS_FILE: Final = Path(__file__).parent / "sessions.json"


def save_sessions(sessions: Sequence[Session], path: Path) -> None:
    """Write sessions to path as JSON, replacing any existing contents."""
    path.write_text(json.dumps(sessions, indent=2), encoding="utf-8")


def load_sessions(path: Path) -> list[Session]:
    """Load sessions from the JSON file at path, or return [] if the path doesn't exist."""
    if not path.exists():
        return []

    return json.loads(path.read_text(encoding="utf-8"))
