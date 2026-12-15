#!/usr/bin/env python3
"""Text-only review inside the offline guest. Output is PRIVATE, not publish-ready.

No MIME rendering, network requests, link navigation, or attachment export.
The repository's exact synthetic fixture may be reviewed on the host.
"""
import argparse
import json
import sys
from email import policy
from email.parser import BytesParser
from html.parser import HTMLParser
from pathlib import Path

from triage_eml import MAX_BYTES, defang, extract_bytes

ROOT = Path(__file__).resolve().parents[1]


class TextAndAnchors(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text = []
        self.anchors = []
        self.active = None
        self.hidden_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.hidden_depth += 1
        if tag in {"p", "div", "br", "tr", "li"}:
            self.text.append("\n")
        if tag == "a":
            self.active = {"href": dict(attrs).get("href", ""), "text": ""}

    def handle_data(self, data):
        if not self.hidden_depth:
            self.text.append(data)
            if self.active is not None:
                self.active["text"] += data

    def handle_endtag(self, tag):
        if tag in {"script", "style"}:
            self.hidden_depth = max(0, self.hidden_depth - 1)
        if tag == "a" and self.active is not None:
            self.anchors.append(self.active)
            self.active = None


def offline_guest_or_fixture(path):
    if path.resolve() == (ROOT / "examples/synthetic-message.txt").resolve():
        return
    product = Path("/sys/class/dmi/id/product_name")
    if sys.platform != "linux" or not product.exists() or "VirtualBox" not in product.read_text():
        raise ValueError("Real evidence review is restricted to the Linux VirtualBox guest")
    interfaces = {p.name for p in Path("/sys/class/net").iterdir()}
    if interfaces != {"lo"}:
        raise ValueError("Disable all VM network adapters first; this reviewer requires loopback only")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message", type=Path)
    parser.add_argument("--page", choices=["summary", "headers", "body", "urls", "attachments"], default="summary")
    parser.add_argument("--offset", type=int, default=0, help="Body character offset")
    parser.add_argument("--limit", type=int, default=2400, help="Maximum displayed body characters")
    args = parser.parse_args(argv)
    try:
        offline_guest_or_fixture(args.message)
        with args.message.open("rb") as handle:
            raw = handle.read(MAX_BYTES + 1)
        data = extract_bytes(raw)
        print("PRIVATE REVIEW - defanged, but still requires privacy review. No external checks performed.")
        print("SHA256:", data["message_sha256"])
        if args.page in {"summary", "headers"}:
            names = ["From", "Reply-To", "Return-Path", "Subject", "Date", "Authentication-Results", "Received-SPF"]
            if args.page == "headers":
                names.extend(["Message-ID", "Received", "DKIM-Signature", "ARC-Authentication-Results"])
            for name in names:
                values = data["headers"][name]
                print(name + ":", " | ".join(values) if values else "NOT PRESENT")
            print("Authentication: receiver assertions only; trust boundary and signatures not verified.")
        if args.page in {"summary", "body"}:
            message = BytesParser(policy=policy.default).parsebytes(raw)
            texts = []
            anchors = []
            stack = [message]
            while stack:
                part = stack.pop()
                if part.get_content_disposition() == "attachment" or part.get_filename() or part.get_content_maintype() == "message":
                    continue
                if part.is_multipart():
                    stack.extend(reversed(part.get_payload()))
                    continue
                if part.get_content_type() not in {"text/plain", "text/html"}:
                    continue
                payload = part.get_payload(decode=True)
                if payload is None:
                    continue
                try:
                    text = payload.decode(part.get_content_charset() or "utf-8", errors="replace")
                except LookupError:
                    text = payload.decode("utf-8", errors="replace")
                if part.get_content_type() == "text/html":
                    reader = TextAndAnchors()
                    reader.feed(text)
                    text = "".join(reader.text)
                    anchors.extend(reader.anchors)
                texts.append(text)
            text = "\n--- MIME text alternative ---\n".join(texts)
            text = "\n".join(line.strip() for line in text.splitlines() if line.strip())
            start = max(0, args.offset)
            limit = max(0, min(args.limit, 12000))
            print("BODY (text only):")
            print(defang(text[start:start + limit]))
            print(f"Body characters: {len(text)}; shown range {start}:{min(start + limit, len(text))}")
            print("ANCHORS:", defang(json.dumps(anchors, ensure_ascii=True)))
        if args.page == "urls":
            print(json.dumps(data["urls"], indent=2, ensure_ascii=True))
        if args.page == "attachments":
            print(json.dumps(data["attachments"], indent=2, ensure_ascii=True))
            print("MIME defects:", ", ".join(data["mime_defects"]) or "none reported")
        return 0
    except (OSError, ValueError, RecursionError) as error:
        print("Review refused/failed:", defang(str(error)), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
