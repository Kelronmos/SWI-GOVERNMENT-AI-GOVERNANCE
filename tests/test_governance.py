import json
import tempfile
import unittest
from pathlib import Path
from swi_gov.governance import Decision, Request, evaluate
from swi_gov.ledger import append_event, verify_ledger


class GovernanceTests(unittest.TestCase):
    def request(self, **changes):
        values = dict(request_id="R-1", purpose="test", evidence_id="E-1", evidence_verified=True,
                      joe_decision="APPROVE", authority_scope="SIMULATION_ONLY",
                      requested_action="RECORD", external_target=False)
        values.update(changes)
        return Request(**values)

    def test_valid_request_is_admitted_but_not_executed(self):
        result = evaluate(self.request())
        self.assertEqual(result.decision, Decision.ADMITTED)
        self.assertEqual(result.state, "ADMISSION_RECORDED_NO_EXECUTION")
        self.assertFalse(result.external_action_performed)
        self.assertFalse(result.production_authorized)

    def test_missing_evidence_is_blocked(self):
        result = evaluate(self.request(evidence_id=None))
        self.assertEqual(result.decision, Decision.BLOCKED)
        self.assertIn("EVIDENCE_MISSING", result.reasons)

    def test_unverified_evidence_is_blocked(self):
        result = evaluate(self.request(evidence_verified=False))
        self.assertIn("EVIDENCE_NOT_VERIFIED", result.reasons)

    def test_joe_approval_is_required(self):
        result = evaluate(self.request(joe_decision="PENDING"))
        self.assertIn("JOE_HUMAN_APPROVAL_NOT_ESTABLISHED", result.reasons)

    def test_external_target_is_blocked(self):
        result = evaluate(self.request(external_target=True))
        self.assertIn("EXTERNAL_TARGET_OUT_OF_SIMULATION_SCOPE", result.reasons)

    def test_ledger_detects_tampering(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "ledger.jsonl"
            append_event(path, {"kind": "test"})
            self.assertTrue(verify_ledger(path)["valid"])
            data = json.loads(path.read_text())
            data["event"]["kind"] = "tampered"
            path.write_text(json.dumps(data) + "\n")
            self.assertFalse(verify_ledger(path)["valid"])


if __name__ == "__main__":
    unittest.main()
