import sqlite3
import tempfile
import unittest
from pathlib import Path

from governance.ai.audit_ledger import AuditLedger


class AuditLedgerTests(unittest.TestCase):
    def test_append_and_verify_after_reopen(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "events.sqlite3"
            ledger = AuditLedger(path)
            first = ledger.append({"request_id": "R-1", "decision": "HOLD"})
            second = ledger.append({"request_id": "R-1", "decision": "CONTINUE"})
            reopened = AuditLedger(path)
            self.assertEqual(first["sequence"], 1)
            self.assertEqual(second["sequence"], 2)
            self.assertEqual(reopened.verify(), (True, 2))

    def test_update_and_delete_are_blocked_by_triggers(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "events.sqlite3"
            ledger = AuditLedger(path)
            ledger.append({"request_id": "R-2", "decision": "REVIEW"})
            with sqlite3.connect(path) as db:
                with self.assertRaises(sqlite3.IntegrityError):
                    db.execute("UPDATE audit_events SET payload_json='{}' WHERE sequence=1")
                with self.assertRaises(sqlite3.IntegrityError):
                    db.execute("DELETE FROM audit_events WHERE sequence=1")
            self.assertEqual(ledger.verify(), (True, 1))

    def test_hash_chain_detects_privileged_file_tampering(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "events.sqlite3"
            ledger = AuditLedger(path)
            ledger.append({"request_id": "R-3", "decision": "ALLOW"})
            with sqlite3.connect(path) as db:
                db.execute("DROP TRIGGER audit_events_no_update")
                db.execute("UPDATE audit_events SET payload_json=? WHERE sequence=1",
                           ('{"decision":"DENY","request_id":"R-3"}',))
            self.assertEqual(ledger.verify(), (False, 0))

    def test_empty_payload_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            ledger = AuditLedger(Path(folder) / "events.sqlite3")
            with self.assertRaises(ValueError):
                ledger.append({})


if __name__ == "__main__":
    unittest.main()
