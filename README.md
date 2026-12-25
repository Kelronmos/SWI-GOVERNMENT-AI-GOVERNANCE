# SWI Government AI Governance

**Version:** 0.1.0 · **Origin:** Trusts Motion · **Mode:** Simulation only

An evidence-first reference implementation for examining governance controls around AI-assisted government workflows. This repository is a research and demonstration baseline. It is **not** a government system, legal opinion, procurement approval, compliance certification, or production deployment.

## Safety boundary

- `PRODUCTION_AUTHORIZED = NO`
- `AUTOMATIC_EXECUTION = NO`
- `LIVE_SIMULATION_EXECUTION = NOT_AUTHORIZED`
- No government, citizen, identity, financial, or other live data is accessed.
- No external API, payment, public-service change, or live action is performed.
- Admission is recorded separately from authorization and action.

## Governance roles

| Role | Responsibility | Cannot do |
|---|---|---|
| JOE | Human verification, approval, rejection, escalation | Delegate human authority to a machine |
| ALITA | Check execution preconditions and integrity | Grant human approval |
| KERNEL | Enforce controlled state transitions | Manufacture evidence or authority |
| Firefly | Alerts | Authorize or execute |
| CEK | Evidence reconciliation | Authorize |
| Commonsense | Lessons and context | Authorize |
| S9 Ledger | Ordered, hash-chained evidence history | Erase or rewrite prior events |

## Non-negotiable distinctions

```text
DATA != EVIDENCE != ADMISSION != AUTHORIZATION != ACTION
UNKNOWN != FALSE
MATCH != PERMIT != EXECUTE
TESTED != PROVEN
PROVEN != SEALED
SEALED != PRODUCTION_AUTHORIZED
CI_GREEN != SWI_AUTHORIZED
```

Authority travels with admission. A passing test is evidence about the tested code path; it is not production authorization. A blocked or failed cycle is preserved and is not automatically resumed.

## Quick start

Requires Python 3.10 or newer. No third-party runtime dependencies are required.

```bash
python -m unittest discover -s tests -v
python -m swi_gov.cli simulate-once --output evidence
python -m swi_gov.cli verify-ledger --path evidence/s9-ledger.jsonl
```

The `simulate-once` command records one synthetic positive-path admission and a hash-chained S9 event. It does not execute the requested action. The committed `evidence/simulation-proof.json` is a run record; rerunning the command appends another event and changes the evidence files.

## Admission rules

A request is blocked unless it has a request ID, purpose, evidence identifier, verified evidence, explicit JOE approval, authority scope, and a requested action. Requests targeting external systems are blocked by this reference implementation. `ADMITTED` means only that the synthetic request met the admission checks; it does not mean permitted, authorized, executed, proven, sealed, or production-ready.

## Evidence and tests

- Unit tests cover the positive admission path, missing and unverified evidence, absent JOE approval, external-target rejection, and ledger tamper detection.
- GitHub Actions runs the unit tests and byte-compilation on pushes and pull requests.
- The simulation proof records its run count, ledger sequence and hash, and explicit no-external-action boundary.

## Research limitations and next review

This is a small reference model, not a complete public-sector governance framework. Before any broader use, independently review threat models, jurisdiction-specific law and policy, privacy impact, accessibility, procurement rules, records retention, human appeal routes, security controls, and operational accountability. Any live integration requires a separately documented authorization process, independent review, and a new scope decision. Nothing in this repository grants that authorization.

## License

No license is declared in this initial research baseline. All rights remain with the rights holder unless a license is added.
