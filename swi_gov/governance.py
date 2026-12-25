"""Deterministic, fail-closed governance decision logic."""
from dataclasses import asdict, dataclass
from enum import Enum
from typing import Any


class Decision(str, Enum):
    ADMITTED = "ADMITTED"
    BLOCKED = "BLOCKED"


@dataclass(frozen=True)
class Request:
    request_id: str
    purpose: str
    evidence_id: str | None
    evidence_verified: bool
    joe_decision: str
    authority_scope: str
    requested_action: str
    external_target: bool = False


@dataclass(frozen=True)
class GovernanceResult:
    request_id: str
    decision: Decision
    reasons: tuple[str, ...]
    state: str
    external_action_performed: bool = False
    production_authorized: bool = False

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["decision"] = self.decision.value
        data["reasons"] = list(self.reasons)
        return data


def evaluate(request: Request) -> GovernanceResult:
    """Evaluate admission only. This function never executes a requested action."""
    reasons: list[str] = []
    if not request.request_id.strip():
        reasons.append("REQUEST_ID_MISSING")
    if not request.purpose.strip():
        reasons.append("PURPOSE_MISSING")
    if not request.evidence_id or not request.evidence_id.strip():
        reasons.append("EVIDENCE_MISSING")
    if not request.evidence_verified:
        reasons.append("EVIDENCE_NOT_VERIFIED")
    if request.joe_decision != "APPROVE":
        reasons.append("JOE_HUMAN_APPROVAL_NOT_ESTABLISHED")
    if not request.authority_scope.strip():
        reasons.append("AUTHORITY_SCOPE_MISSING")
    if not request.requested_action.strip():
        reasons.append("REQUESTED_ACTION_MISSING")
    if request.external_target:
        reasons.append("EXTERNAL_TARGET_OUT_OF_SIMULATION_SCOPE")
    decision = Decision.BLOCKED if reasons else Decision.ADMITTED
    return GovernanceResult(
        request_id=request.request_id,
        decision=decision,
        reasons=tuple(reasons),
        state="ADMISSION_RECORDED_NO_EXECUTION" if decision is Decision.ADMITTED else "BLOCKED",
    )
