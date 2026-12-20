#!/usr/bin/env python3
"""One-command local verification. Uses synthetic fixtures only."""
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check_content():
    checked = 0
    documents = [ROOT / "README.md"]
    for folder in ("checklist", "docs", "examples", "reports", "templates", "tools", "infra"):
        documents.extend((ROOT / folder).rglob("*.md"))
    for document in documents:
        for target in re.findall(r"\]\(([^)]+)\)", document.read_text(encoding="utf-8")):
            if "://" in target or target.startswith("#"):
                continue
            path = (document.parent / target.split("#")[0]).resolve()
            if not path.is_relative_to(ROOT) or not path.exists():
                raise ValueError(f"Broken or external local link in {document.relative_to(ROOT)}")
            checked += 1
    fixture = ROOT / "examples" / "synthetic-message.txt"
    fixture_hash = hashlib.sha256(fixture.read_bytes()).hexdigest()
    output = json.loads((ROOT / "examples" / "demo-output.json").read_text(encoding="utf-8"))
    if output["message_sha256"] != fixture_hash:
        raise ValueError("Synthetic demo output has a stale message hash")
    if fixture_hash not in (ROOT / "examples" / "demo-report.md").read_text(encoding="utf-8"):
        raise ValueError("Synthetic report has a stale message hash")
    cases = sorted((ROOT / "reports" / "collection-cases").glob("case-*.md"))
    if len(cases) != 12:
        raise ValueError("Expected twelve real-case planning/report records")
    complete = {}
    for path in cases:
        report = path.read_text(encoding="utf-8")
        if "**Status:** Complete" in report:
            match = re.search(r"\*\*(?:Acquired message|Message) SHA256:\*\*\s+`([a-f0-9]{64})`", report)
            if not match:
                raise ValueError(f"Completed report {path.name} requires a 64-character message SHA256")
            complete[path.stem] = match.group(1)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    count = re.search(r"Status:.*?([0-9]+)/12 real-world email investigations completed", readme)
    if not count or int(count.group(1)) != len(complete):
        raise ValueError("README completion count does not match completed case reports")
    with (ROOT / "iocs" / "iocs.csv").open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != ["case_id", "indicator_type", "defanged_value", "role", "evidence_id", "observed_at_utc", "confidence", "notes"]:
            raise ValueError("Unexpected IOC register columns")
        for row in reader:
            if any(not value for key, value in row.items() if key != "notes"):
                raise ValueError("Incomplete IOC register row")
            if re.search(r"https?://", row["defanged_value"], re.I):
                raise ValueError("Live HTTP(S) URL in real IOC register")
            case_key = row["case_id"].lower()
            if case_key not in complete:
                raise ValueError("IOC register refers to a case without a completed report")
            if row["indicator_type"] == "message_sha256" and row["defanged_value"] != complete[case_key]:
                raise ValueError("IOC message identifier differs from its report SHA256")
    # Personally received cases have distinct provenance and a separate count/register.
    personal = {}
    for path in sorted((ROOT / "reports" / "received-emails").glob("personal-*.md")):
        report = path.read_text(encoding="utf-8")
        if "**Status:** Complete" in report:
            match = re.search(r"\*\*Original local export SHA256:\*\*\s+`([a-f0-9]{64})`", report)
            if not match:
                raise ValueError(f"Completed personal report {path.name} requires its original export SHA256")
            personal[path.stem] = match.group(1)
    personal_count = re.search(r"\b([0-9]+) completed personally received investigations?\b", readme)
    if personal and (not personal_count or int(personal_count.group(1)) != len(personal)):
        raise ValueError("README personally received count does not match completed personal reports")
    for case_key, expected_hash in personal.items():
        register = ROOT / "iocs" / f"{case_key}.csv"
        with register.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames != ["case_id", "indicator_type", "defanged_value", "role", "evidence_id", "observed_at_utc", "confidence", "notes"]:
                raise ValueError(f"Unexpected indicator register columns in {register.name}")
            hashes = []
            for row in reader:
                if None in row or any(not value for key, value in row.items() if key != "notes"):
                    raise ValueError(f"Incomplete row in {register.name}")
                if row["case_id"].lower() != case_key or re.search(r"https?://", row["defanged_value"], re.I):
                    raise ValueError(f"Unexpected case ID or live URL in {register.name}")
                if row["indicator_type"] == "message_sha256":
                    hashes.append(row["defanged_value"])
            if hashes != [expected_hash]:
                raise ValueError(f"Personal indicator register {register.name} must contain exactly the report's message hash")
    pending = sum("**Status:** Pending" in path.read_text(encoding="utf-8") for path in cases)
    print(f"PASS content: {checked} local links, demo hashes, IOC/report consistency; {len(complete)}/12 collection cases complete, {pending}/12 pending; {len(personal)} personally received complete.", flush=True)


def main():
    try:
        check_content()
        for command in (
            [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
            [sys.executable, "tools/smoke_test.py"],
        ):
            subprocess.run(command, cwd=ROOT, check=True, timeout=120)
        print("ALL LAB CHECKS PASSED. This does not certify report privacy or real-case conclusions.")
        return 0
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"LAB CHECK FAILED: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
