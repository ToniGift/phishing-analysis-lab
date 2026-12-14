#!/usr/bin/env python3
"""Exercise the complete CLI with twelve harmless, generated MIME messages."""

import hashlib
import json
import subprocess
import sys
import tempfile
from email.message import EmailMessage
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def scenarios():
    cases = []

    def message(body):
        msg = EmailMessage()
        msg["From"] = "training@example.invalid"
        msg["To"] = "student@example.invalid"
        msg["Subject"] = "SYNTHETIC TEST ONLY"
        msg.set_content(body)
        return msg

    cases.append(("credential-themed link", message("Verify: https://login.example/verify"), 1, 0))
    cases.append(("payment-only BEC pattern", message("Please change the payment account. Reply for details."), 0, 0))
    cases.append(("delivery-themed link", message("Delivery: https://delivery.example/parcel"), 1, 0))

    attached = message("Please review the harmless attached text.")
    attached.add_attachment(b"SYNTHETIC DATA ONLY\n", maintype="application", subtype="octet-stream", filename="invoice.docm")
    cases.append(("misleading attachment extension", attached, 0, 1))

    pdf = message("PDF-named synthetic text, not a real PDF.")
    pdf.add_attachment(b"NOT A PDF: training text only\n", maintype="application", subtype="pdf", filename="notice.pdf")
    cases.append(("declared PDF is not proof of type", pdf, 0, 1))

    qr = message("QR-themed lure. Image analysis is outside the extractor's scope.")
    qr.add_attachment(b"PLACEHOLDER: NOT A QR CODE\n", maintype="image", subtype="png", filename="qr-placeholder.png")
    cases.append(("QR limitation and image hash", qr, 0, 1))

    mismatch = message("HTML alternative follows.")
    mismatch.add_alternative('<a href="https://actual.example/">https://display.example/</a>', subtype="html")
    cases.append(("displayed link versus href", mismatch, 2, 0))

    tracking = message("Image reference follows.")
    tracking.add_alternative('<img src="https://pixel.example/open?id=synthetic" width="1" height="1">', subtype="html")
    cases.append(("tracking image reference", tracking, 1, 0))

    forged = message("Header assertions are unverified.")
    forged["Authentication-Results"] = "untrusted.example; spf=pass; dkim=pass; dmarc=pass"
    cases.append(("forged authentication pass", forged, 0, 0))

    encoded = message("Placeholder")
    encoded.set_content("https://encoded.example/path?x=1&y=2", cte="base64")
    cases.append(("base64 body decoding", encoded, 1, 0))

    short = message("Short link: https://short.example/demo")
    cases.append(("short link without navigation", short, 1, 0))
    cases.append(("ordinary message without IOCs", message("Team meeting is at ten. Thank you."), 0, 0))
    return cases


def main():
    with tempfile.TemporaryDirectory(prefix="phishing-lab-synthetic-") as temporary:
        directory = Path(temporary)
        for index, (name, message, url_count, attachment_count) in enumerate(scenarios(), 1):
            raw = message.as_bytes()
            sample = directory / f"synthetic-{index:02}.eml"
            output = directory / f"synthetic-{index:02}.json"
            sample.write_bytes(raw)
            command = [sys.executable, str(ROOT / "tools" / "triage_eml.py"), str(sample), "--output", str(output)]
            result = subprocess.run(command, capture_output=True, text=True, timeout=30)
            if result.returncode:
                raise RuntimeError(f"Scenario {index} failed: {result.stderr}")
            data = json.loads(output.read_text(encoding="utf-8"))
            assert data["message_sha256"] == hashlib.sha256(raw).hexdigest(), name
            assert len(data["urls"]) == url_count, name
            assert len(data["attachments"]) == attachment_count, name
            assert data["authentication"]["status"] == "not independently verified", name
            assert all(not x["url"].lower().startswith(("http://", "https://")) for x in data["urls"]), name
            for record, part in zip(data["attachments"], message.iter_attachments()):
                payload = part.get_payload(decode=True)
                assert record["sha256"] == hashlib.sha256(payload).hexdigest(), name
            print(f"PASS {index:02}: {name}")
    print("12/12 synthetic CLI scenarios passed. No real emails, network scans, or verdicts were used.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
