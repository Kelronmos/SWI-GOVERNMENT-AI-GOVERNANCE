"""One bounded positive-path simulation; never invokes external systems."""
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from .governance import Request, evaluate
from .ledger import append_event, verify_ledger


def run_once(output_dir: str | Path) -> dict[str, Any]:
    root = Path(output_dir)
    ledger_path = root / "s9-ledger.jsonl"
    request = Request(
        request_id="SWI-GOV-SIM-0001",
        purpose="Demonstrate evidence-backed admission in a synthetic government AI workflow",
        evidence_id="SYNTHETIC-EVIDENCE-0001",
        evidence_verified=True,
        joe_decision="APPROVE",
        authority_scope="SIMULATION_ONLY",
        requested_action="RECORD_SIMULATED_DECISION",
        external_target=False,
    )
    result = evaluate(request)
    if result.decision.value != "ADMITTED":
        raise RuntimeError(f"Synthetic positive-path preconditions failed: {result.reasons}")
    event = {
        "event_type": "SIMULATION_ADMISSION",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "request": request.__dict__,
        "governance_result": result.to_dict(),
        "execution": {
            "simulation_only": True,
            "external_action_performed": False,
            "production_authorized": False,
            "live_simulation_execution": "NOT_AUTHORIZED",
        },
    }
    record = append_event(ledger_path, event)
    proof = {
        "proof_type": "SYNTHETIC_GOVERNANCE_SIMULATION",
        "run_count": 1,
        "request_id": request.request_id,
        "decision": result.decision.value,
        "state": result.state,
        "ledger_sequence": record["sequence"],
        "ledger_record_hash": record["hash"],
        "ledger_verification": verify_ledger(ledger_path),
        "external_action_performed": False,
        "production_authorized": False,
        "limitations": [
            "Synthetic inputs only; no government data or identity was accessed.",
            "No API, network integration, payment, public service, or external action was invoked.",
            "This proof establishes only the recorded local simulation, not production readiness.",
        ],
    }
    root.mkdir(parents=True, exist_ok=True)
    (root / "simulation-proof.json").write_text(__import__("json").dumps(proof, indent=2) + "\n", encoding="utf-8")
    return proof
