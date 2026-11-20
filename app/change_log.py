import csv
import json
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from .config import CHANGE_LOG_CSV_PATH
from .models import ChangeLog, User


_CSV_FIELDS = (
    "id",
    "timestamp",
    "actor_id",
    "actor_username",
    "actor_role",
    "action",
    "entity_type",
    "entity_id",
    "changes",
)


def record_change(
    db: Session,
    *,
    actor: User,
    action: str,
    entity_type: str,
    entity_id: int | str,
    changes: dict,
) -> ChangeLog:
    timestamp = datetime.now(timezone.utc)
    entry = ChangeLog(
        timestamp=timestamp,
        actor_id=actor.id,
        actor_username=actor.username,
        actor_role=actor.role,
        action=action,
        entity_type=entity_type,
        entity_id=str(entity_id),
        changes=json.dumps(changes, sort_keys=True, ensure_ascii=False),
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)

    CHANGE_LOG_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    needs_header = (
        not CHANGE_LOG_CSV_PATH.exists()
        or CHANGE_LOG_CSV_PATH.stat().st_size == 0
    )
    with CHANGE_LOG_CSV_PATH.open(
        "a",
        encoding="utf-8",
        newline="",
    ) as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=_CSV_FIELDS)
        if needs_header:
            writer.writeheader()
        writer.writerow(
            {
                "id": entry.id,
                "timestamp": timestamp.isoformat(),
                "actor_id": actor.id,
                "actor_username": actor.username,
                "actor_role": actor.role,
                "action": action,
                "entity_type": entity_type,
                "entity_id": entity_id,
                "changes": entry.changes,
            }
        )

    return entry
