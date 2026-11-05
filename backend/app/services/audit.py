import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from app.core.config import settings


def audit_event(event_type: str, payload: dict[str, Any]) -> None:
    path = Path(settings.audit_log_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    event = {
        "event_type": event_type,
        "payload": payload,
        "timestamp": datetime.now(UTC).isoformat(),
    }
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, default=str) + "\n")
