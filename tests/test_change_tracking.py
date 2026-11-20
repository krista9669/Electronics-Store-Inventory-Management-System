import csv
import io
import json

from PIL import Image

from app.db import SessionLocal
from app.models import ChangeLog


def create_png():
    image_bytes = io.BytesIO()
    Image.new("RGB", (10, 10), color="blue").save(
        image_bytes,
        format="PNG",
    )
    image_bytes.seek(0)
    return image_bytes


def test_component_edits_and_image_changes_are_in_database_and_csv(
    client,
    admin_token,
    isolate_change_log_csv,
    monkeypatch,
    tmp_path,
):
    from app import main

    upload_dir = tmp_path / "components"
    upload_dir.mkdir()
    monkeypatch.setattr(main, "UPLOAD_DIR", upload_dir)
    headers = {"Authorization": f"Bearer {admin_token}"}

    updated = client.patch(
        "/api/inventory/1",
        json={"unit_price": 701.25},
        headers=headers,
    )
    assert updated.status_code == 200

    uploaded = client.post(
        "/api/inventory/1/image",
        headers=headers,
        files={"file": ("board.png", create_png(), "image/png")},
    )
    assert uploaded.status_code == 200
    image_url = uploaded.json()["image_url"]

    removed = client.delete(
        "/api/inventory/1/image",
        headers=headers,
    )
    assert removed.status_code == 200

    with SessionLocal() as db:
        entries = (
            db.query(ChangeLog)
            .order_by(ChangeLog.id)
            .all()
        )

    assert [entry.action for entry in entries] == [
        "COMPONENT_UPDATED",
        "IMAGE_ADDED",
        "IMAGE_REMOVED",
    ]
    assert all(entry.actor_username == "admin" for entry in entries)
    assert all(entry.timestamp is not None for entry in entries)

    update_details = json.loads(entries[0].changes)
    assert update_details["before"]["unit_price"] == 650.0
    assert update_details["after"]["unit_price"] == 701.25
    assert json.loads(entries[1].changes)["new_image_url"] == image_url
    assert json.loads(entries[2].changes)["old_image_url"] == image_url
    assert json.loads(entries[2].changes)["new_image_url"] is None

    with isolate_change_log_csv.open(
        "r",
        encoding="utf-8",
        newline="",
    ) as csv_file:
        csv_entries = list(csv.DictReader(csv_file))

    assert [entry["action"] for entry in csv_entries] == [
        entry.action for entry in entries
    ]
    assert [entry["actor_username"] for entry in csv_entries] == [
        "admin",
        "admin",
        "admin",
    ]
    assert json.loads(csv_entries[0]["changes"]) == update_details
