#!/usr/bin/env python3
"""Build a NoCloud setup ISO, carrying only explicit public project files.

Requires pycdlib in a separate host setup venv. The resulting ISO and access
file contain a generated guest password: keep them outside the public repo.
"""
import argparse
import base64
import io
import json
import secrets
import tarfile
from pathlib import Path

import pycdlib

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_DIRECTORIES = (".github", "checklist", "docs", "examples", "iocs", "reports", "templates", "tests", "tools", "infra")
ALLOWED_SUFFIXES = {".md", ".py", ".txt", ".json", ".csv", ".sh", ".ps1", ".yml", ".png"}


def payload():
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as archive:
        for name in ("README.md", ".gitignore", ".gitattributes"):
            archive.add(ROOT / name, arcname=name, recursive=False)
        for name in PUBLIC_DIRECTORIES:
            for path in sorted((ROOT / name).rglob("*")):
                if path.is_file() and path.suffix in ALLOWED_SUFFIXES and "__pycache__" not in path.parts:
                    archive.add(path, arcname=path.relative_to(ROOT).as_posix(), recursive=False)
    return buffer.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="Dedicated private VM folder outside this checkout")
    args = parser.parse_args()
    directory = args.destination.resolve()
    if directory == ROOT or directory.is_relative_to(ROOT):
        parser.error("The seed contains a password; choose a VM folder outside this repository")
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "lab-setup-seed.iso"
    access = directory / "LOCAL-VM-ACCESS.txt"
    if target.exists() or access.exists():
        parser.error("Refusing to overwrite an existing setup ISO or guest access file")
    password = secrets.token_urlsafe(24)
    config = {
        "hostname": "phishing-lab",
        "manage_etc_hosts": True,
        "ssh_pwauth": False,
        "users": [{"name": "analyst", "gecos": "Phishing Lab Analyst", "groups": ["sudo"], "shell": "/bin/bash", "lock_passwd": False}],
        "chpasswd": {"expire": False, "users": [{"name": "analyst", "password": password, "type": "text"}]},
        "write_files": [
            {"path": "/opt/lab-payload.tar.gz", "encoding": "b64", "content": base64.b64encode(payload()).decode()},
            {"path": "/opt/guest-bootstrap.sh", "permissions": "0700", "content": (ROOT / "infra" / "guest-bootstrap.sh").read_text(encoding="utf-8")},
        ],
        "runcmd": [["bash", "/opt/guest-bootstrap.sh"]],
        "power_state": {"delay": "now", "mode": "poweroff", "timeout": 30, "condition": True},
    }
    user_data = ("#cloud-config\n" + json.dumps(config, indent=2) + "\n").encode()
    metadata = b"instance-id: phishing-lab-initial-setup-v1\nlocal-hostname: phishing-lab\n"
    iso = pycdlib.PyCdlib()
    iso.new(interchange_level=3, joliet=3, rock_ridge="1.09", vol_ident="cidata")
    for filename, iso_name, data in (("user-data", "USERDATA.;1", user_data), ("meta-data", "METADATA.;1", metadata)):
        iso.add_fp(io.BytesIO(data), len(data), iso_path="/" + iso_name, rr_name=filename, joliet_path="/" + filename)
    iso.write(str(target))
    iso.close()
    with access.open("x", encoding="utf-8") as handle:
        handle.write("Private local VM access. Do not publish or paste into chat.\nVM: Phishing-Analysis-Lab\nUsername: analyst\nPassword: " + password + "\nNo SSH password login; use the local VirtualBox console.\n")
    print("Created setup ISO and private local guest access file. Password was not printed.")


if __name__ == "__main__":
    main()
