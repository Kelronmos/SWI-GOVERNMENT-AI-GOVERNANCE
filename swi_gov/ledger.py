"""Append-only hash-chained JSONL evidence ledger."""
import hashlib
import json
from pathlib import Path
from typing import Any

GENESIS = "0" * 64


def _canonical(payload: dict[str, Any]) -> bytes:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def append_event(path: str | Path, event: dict[str, Any]) -> dict[str, Any]:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    verification = verify_ledger(target)
    if not verification["valid"]:
        raise ValueError("Ledger integrity check failed; refusing append")
    previous = verification["last_hash"]
    record = {"sequence": verification["event_count"] + 1, "previous_hash": previous, "event": event}
    record["hash"] = hashlib.sha256(_canonical(record)).hexdigest()
    with target.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record, sort_keys=True, ensure_ascii=False) + "\n")
    return record


def verify_ledger(path: str | Path) -> dict[str, Any]:
    target = Path(path)
    if not target.exists():
        return {"valid": True, "event_count": 0, "last_hash": GENESIS, "error": None}
    previous = GENESIS
    count = 0
    try:
        with target.open(encoding="utf-8") as stream:
            for line_number, line in enumerate(stream, start=1):
                if not line.strip():
                    continue
                record = json.loads(line)
                supplied_hash = record.pop("hash")
                if record.get("sequence") != count + 1 or record.get("previous_hash") != previous:
                    raise ValueError(f"chain_link_invalid_at_line_{line_number}")
                calculated = hashlib.sha256(_canonical(record)).hexdigest()
                if calculated != supplied_hash:
                    raise ValueError(f"record_hash_invalid_at_line_{line_number}")
                previous = supplied_hash
                count += 1
        return {"valid": True, "event_count": count, "last_hash": previous, "error": None}
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        return {"valid": False, "event_count": count, "last_hash": previous, "error": str(exc)}
