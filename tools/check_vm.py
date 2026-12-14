#!/usr/bin/env python3
"""Read-only VirtualBox isolation audit for the dedicated analysis VM."""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", default="Phishing-Analysis-Lab")
    args = parser.parse_args(argv)
    executable = shutil.which("VBoxManage")
    if not executable and os.name == "nt":
        candidate = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Oracle/VirtualBox/VBoxManage.exe"
        if candidate.exists():
            executable = str(candidate)
    if not executable:
        print("FAIL: VirtualBox CLI not found.", file=sys.stderr)
        return 1
    result = subprocess.run([executable, "showvminfo", args.name, "--machinereadable"], capture_output=True, text=True, timeout=30)
    if result.returncode:
        print("FAIL: cannot read the VM configuration. Run this audit from a host terminal with VirtualBox access.", file=sys.stderr)
        return 1
    fields = {}
    for line in result.stdout.splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            try:
                fields[key.strip('"')] = json.loads(value)
            except json.JSONDecodeError:
                fields[key.strip('"')] = value.strip('"')
    checks = {
        "clipboard disabled": fields.get("clipboard") == "disabled" and fields.get("clipboard_file_transfers") == "off",
        "drag and drop disabled": fields.get("draganddrop") == "disabled",
        "USB controllers disabled": all(fields.get(key) == "off" for key in ("usb", "ehci", "xhci")),
        "remote display disabled": fields.get("vrde") == "off",
        "all network adapters absent/disconnected": all(
            fields.get(f"nic{index}", "none") in {"none", "null"} or fields.get(f"cableconnected{index}") == "off"
            for index in range(1, 37)
        ),
        "no shared folders": not any(key.startswith(("SharedFolder", "TransientSharedFolder")) for key in fields),
        "no NAT port forwarding": not any(key.startswith("Forwarding(") for key in fields),
        "serial ports disabled": all(fields.get(f"uart{index}", "off") == "off" for index in range(1, 5)),
        "no setup/transfer ISO attached": not any(isinstance(value, str) and value.lower().endswith(".iso") for value in fields.values()),
    }
    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}: {name}")
    snapshots = subprocess.run([executable, "snapshot", args.name, "list", "--machinereadable"], capture_output=True, text=True, timeout=30)
    snapshot_exists = snapshots.returncode == 0 and '="clean-tools-installed"' in snapshots.stdout
    print(f"{'PASS' if snapshot_exists else 'FAIL'}: clean-tools-installed snapshot exists")
    print("This configuration audit does not prove a guest OS or attachment is safe.")
    return 0 if all(checks.values()) and snapshot_exists else 1


if __name__ == "__main__":
    raise SystemExit(main())
