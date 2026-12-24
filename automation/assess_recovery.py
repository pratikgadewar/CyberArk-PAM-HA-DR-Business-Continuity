"""Evaluate synthetic DR exercise timelines, not live infrastructure."""
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

GATES = {
    "G01": "Incident scope and authority recorded",
    "G02": "Primary writer isolation confirmed",
    "G03": "Recovery point integrity attested",
    "G04": "Approved recovery approach reviewed",
    "G05": "Authentication and authorized access tested",
    "G06": "Password-management workflow tested",
    "G07": "Session and recording workflow tested",
    "G08": "Application credential workflow tested",
    "G09": "Audit and security controls verified",
    "G10": "Business owner acceptance recorded",
}
FIELDS = {"scenario_id", "outage_at", "recovery_point_at", "service_restored_at",
          "assessed_at", "rpo_target_minutes", "rto_target_minutes", "checks"}
UTC = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")
DEMO = re.compile(r"DEMO-[A-Z0-9]+(?:-[A-Z0-9]+)*")


def strict_object(pairs):
    result = {}
    for key, val in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = val
    return result


def timestamp(value, label, optional=False):
    if value is None and optional:
        return None
    if not isinstance(value, str) or not UTC.fullmatch(value):
        raise ValueError(f"{label}: expected UTC YYYY-MM-DDTHH:MM:SSZ")
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")


def target(value, label):
    if type(value) is not int or not 0 <= value <= 525600:
        raise ValueError(f"{label}: expected integer minutes from 0 to 525600")
    return value


def assess(data):
    if not isinstance(data, dict) or set(data) != FIELDS:
        raise ValueError("Unexpected or missing top-level input fields")
    scenario = data["scenario_id"]
    if not isinstance(scenario, str) or not DEMO.fullmatch(scenario):
        raise ValueError("Use a fictional DEMO-prefixed scenario ID")
    outage = timestamp(data["outage_at"], "outage_at")
    point = timestamp(data["recovery_point_at"], "recovery_point_at", True)
    restored = timestamp(data["service_restored_at"], "service_restored_at", True)
    assessed = timestamp(data["assessed_at"], "assessed_at")
    if assessed < outage or (point and point > outage) or (
        restored and not outage <= restored <= assessed
    ):
        raise ValueError("Invalid exercise chronology")
    rpo = target(data["rpo_target_minutes"], "rpo_target_minutes")
    rto = target(data["rto_target_minutes"], "rto_target_minutes")
    rows = data["checks"]
    if not isinstance(rows, list):
        raise ValueError("checks must be a list")
    checks = {}
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"gate_id", "status", "evidence_id"}:
            raise ValueError("Invalid gate record fields")
        gate, status, evidence = row["gate_id"], row["status"], row["evidence_id"]
        if not isinstance(gate, str) or gate not in GATES or gate in checks:
            raise ValueError("Unknown or duplicate gate ID")
        if status not in ("PASS", "FAIL", "PENDING"):
            raise ValueError("Unknown gate status")
        if not isinstance(evidence, str) or (evidence and not DEMO.fullmatch(evidence)):
            raise ValueError("Evidence IDs must be fictional DEMO labels or blank")
        if status == "PASS" and not evidence:
            raise ValueError("PASS requires fictional evidence ID")
        checks[gate] = dict(row, check=GATES[gate])
    if set(checks) != set(GATES):
        raise ValueError("All ten distinct gates are mandatory")

    # A claimed recovery point is not assessable unless integrity is attested.
    point_seconds = (outage - point).total_seconds() if point and checks["G03"]["status"] == "PASS" else None
    # Restoration means end-to-end service; technical checks and acceptance
    # must all be complete before treating a supplied timestamp as confirmed.
    restoration_confirmed = restored is not None and all(
        checks[f"G{i:02}"]["status"] == "PASS" for i in range(5, 11)
    )
    restore_seconds = (restored - outage).total_seconds() if restoration_confirmed else None
    elapsed = (assessed - outage).total_seconds()

    def objective(name, seconds, limit):
        status = "UNKNOWN" if seconds is None else ("MET" if seconds <= limit * 60 else "BREACHED")
        return {"objective": name, "target_minutes": limit,
                "observed_minutes": None if seconds is None else round(seconds / 60, 2),
                "status": status}

    objectives = [objective("RPO", point_seconds, rpo), objective("RTO", restore_seconds, rto)]
    # If no confirmed restoration yet, elapsed outage can already demonstrate
    # an RTO breach. It cannot demonstrate RTO satisfaction.
    if restore_seconds is None and elapsed > rto * 60:
        objectives[1]["status"] = "BREACHED"
    counts = {s: sum(row["status"] == s for row in checks.values()) for s in ("PASS", "FAIL", "PENDING")}
    blockers = [f"{g}: {checks[g]['status']}" for g in GATES if checks[g]["status"] != "PASS"]
    blockers += [f"{o['objective']}: {o['status']}" for o in objectives if o["status"] != "MET"]
    return {
        "scenario_id": scenario,
        "scope": "Fictional offline exercise; not production recovery approval",
        "decision": "REVIEW_READY" if not blockers else "HOLD",
        "objectives": objectives,
        "elapsed_at_assessment_minutes": round(elapsed / 60, 2),
        "restoration_confirmed_by_input": restoration_confirmed,
        "counts": counts,
        "checks": [checks[g] for g in GATES],
        "blockers": blockers,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"), object_pairs_hook=strict_object)
        result = assess(data)
    except (OSError, ValueError, TypeError) as exc:
        print(f"Invalid input: {exc}", file=sys.stderr)
        return 3
    print(json.dumps(result, indent=2))
    return 0 if result["decision"] == "REVIEW_READY" else 2


if __name__ == "__main__":
    sys.exit(main())
