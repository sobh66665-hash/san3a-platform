"""Local SQLite append-only audit ledger prototype.

This is a durable local-file implementation when its database file is stored on a
persistent, access-controlled volume. It is NOT wired to GitHub Actions or San3a
production. SQLite triggers prevent ordinary UPDATE/DELETE through this database,
while the hash chain detects payload/order tampering. A privileged filesystem/DB
owner can still replace the file or drop triggers; use external signed anchoring
and independent backups before treating it as tamper-resistant.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
from contextlib import closing
from pathlib import Path
from typing import Any, Mapping

GENESIS = "GENESIS"


def _canonical(payload: Mapping[str, Any]) -> str:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _event_hash(previous_hash: str, payload_json: str) -> str:
    return hashlib.sha256((previous_hash + "\n" + payload_json).encode("utf-8")).hexdigest()


class AuditLedger:
    """Append-only event store backed by a caller-selected SQLite file."""

    def __init__(self, database_path: str | Path):
        self.database_path = str(database_path)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database_path, timeout=10)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("PRAGMA synchronous = FULL")
        return connection

    def _initialize(self) -> None:
        with closing(self._connect()) as db, db:
            db.execute("PRAGMA journal_mode = WAL")
            db.execute("""
                CREATE TABLE IF NOT EXISTS audit_events (
                    sequence INTEGER PRIMARY KEY AUTOINCREMENT,
                    previous_hash TEXT NOT NULL,
                    event_hash TEXT NOT NULL UNIQUE,
                    payload_json TEXT NOT NULL,
                    created_at_utc TEXT NOT NULL DEFAULT
                      (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
                )
            """)
            db.executescript("""
                CREATE TRIGGER IF NOT EXISTS audit_events_no_update
                BEFORE UPDATE ON audit_events
                BEGIN SELECT RAISE(ABORT, 'audit ledger is append-only'); END;
                CREATE TRIGGER IF NOT EXISTS audit_events_no_delete
                BEFORE DELETE ON audit_events
                BEGIN SELECT RAISE(ABORT, 'audit ledger is append-only'); END;
            """)

    def append(self, payload: Mapping[str, Any]) -> dict[str, Any]:
        if not isinstance(payload, Mapping) or not payload:
            raise ValueError("audit payload must be a non-empty mapping")
        payload_json = _canonical(payload)
        with closing(self._connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute(
                "SELECT event_hash FROM audit_events ORDER BY sequence DESC LIMIT 1"
            ).fetchone()
            previous_hash = row["event_hash"] if row else GENESIS
            digest = _event_hash(previous_hash, payload_json)
            cursor = db.execute(
                "INSERT INTO audit_events(previous_hash,event_hash,payload_json) VALUES(?,?,?)",
                (previous_hash, digest, payload_json),
            )
            sequence = cursor.lastrowid
        return {
            "sequence": sequence,
            "previous_hash": previous_hash,
            "event_hash": digest,
            "payload_json": payload_json,
        }

    def verify(self) -> tuple[bool, int]:
        previous_hash = GENESIS
        count = 0
        with closing(self._connect()) as db, db:
            rows = db.execute(
                "SELECT sequence, previous_hash, event_hash, payload_json "
                "FROM audit_events ORDER BY sequence"
            ).fetchall()
        expected_sequence = 1
        for row in rows:
            if row["sequence"] != expected_sequence or row["previous_hash"] != previous_hash:
                return False, count
            try:
                payload = json.loads(row["payload_json"])
            except (TypeError, json.JSONDecodeError):
                return False, count
            if not isinstance(payload, dict):
                return False, count
            if _canonical(payload) != row["payload_json"]:
                return False, count
            expected_hash = _event_hash(previous_hash, row["payload_json"])
            if row["event_hash"] != expected_hash:
                return False, count
            previous_hash = expected_hash
            expected_sequence += 1
            count += 1
        return True, count
