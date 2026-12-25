import argparse
import json
from .simulation import run_once
from .ledger import verify_ledger


def main() -> None:
    parser = argparse.ArgumentParser(description="SWI governance simulation-only reference CLI")
    commands = parser.add_subparsers(dest="command", required=True)
    simulate = commands.add_parser("simulate-once", help="run one synthetic positive-path simulation")
    simulate.add_argument("--output", default="evidence")
    verify = commands.add_parser("verify-ledger", help="verify an S9 JSONL ledger")
    verify.add_argument("--path", default="evidence/s9-ledger.jsonl")
    args = parser.parse_args()
    if args.command == "simulate-once":
        print(json.dumps(run_once(args.output), indent=2))
    else:
        result = verify_ledger(args.path)
        print(json.dumps(result, indent=2))
        if not result["valid"]:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
