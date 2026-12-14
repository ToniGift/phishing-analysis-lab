#!/usr/bin/env python3
"""Offline MIME evidence extraction. No network, rendering, or attachment export.

Run only in the isolated VM for real evidence. Output remains private until reviewed.
"""

import argparse
import hashlib
import html
import ipaddress
import json
import re
import sys
from datetime import datetime, timezone
from email import policy
from email.parser import BytesParser
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

MAX_BYTES = 25 * 1024 * 1024
URL_PATTERN = re.compile(r"https?://[^\s<>\"'\x00-\x1f]+", re.IGNORECASE)
IPV4_PATTERN = re.compile(r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])")
DOMAIN_PATTERN = re.compile(
    r"(?<![\w.\]])(?:[\w-]+\.)+[a-zA-Z\u0080-\uffff]{2,63}(?![\w.])"
)
SCHEME_PATTERN = re.compile(r"\b(https?|ftp)://", re.IGNORECASE)
HEADERS = (
    "From", "To", "Cc", "Reply-To", "Return-Path", "Subject", "Date",
    "Message-ID", "Received", "Authentication-Results",
    "ARC-Authentication-Results", "Received-SPF", "DKIM-Signature",
)


def defang(value):
    """Best-effort display defanging, not anonymization or exhaustive IOC parsing."""
    value = str(value)
    value = SCHEME_PATTERN.sub(
        lambda m: {"http": "hxxp", "https": "hxxps", "ftp": "fxp"}[m[1].lower()] + "://",
        value,
    )
    value = DOMAIN_PATTERN.sub(lambda m: m[0].replace(".", "[.]"), value)
    value = re.sub(r"(?<!\[)@(?!\])", "[@]", value)

    def replace_ip(match):
        try:
            ipaddress.ip_address(match[0])
            return match[0].replace(".", "[.]")
        except ValueError:
            return match[0]

    value = IPV4_PATTERN.sub(replace_ip, value)
    # IPv6 literals commonly seen in Received headers and URL authorities.
    value = re.sub(
        r"(?<![\w:])(?:[0-9A-Fa-f]{0,4}:){2,}[0-9A-Fa-f:.%]+",
        lambda m: _defang_ipv6(m[0]), value,
    )
    # Escape control characters, including ANSI and bidi controls, in text output.
    return "".join(
        c if c in "\n\t" or (c.isprintable() and c not in "\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069")
        else f"\\u{ord(c):04x}" for c in value
    )


def _defang_ipv6(value):
    try:
        ipaddress.IPv6Address(value)
    except ValueError:
        return value
    return value.replace(":", "[:]")


class HTMLReferences(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.references = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in {"href", "src", "action", "poster", "background"} and value:
                self.references.append((tag, name, value))

    handle_startendtag = handle_starttag


def extract_bytes(raw):
    if len(raw) > MAX_BYTES:
        raise ValueError("Message exceeds the 25 MiB analysis limit")
    message = BytesParser(policy=policy.default).parsebytes(raw)
    defects = []
    attachments = []
    urls = {}
    html_references = []
    part_count = 0

    def add_url(value, part_number, location):
        # Text regex can include prose punctuation: trim only at this stage.
        if location == "text":
            value = value.rstrip(".,;!?)\u3002")
        try:
            parsed = urlsplit(value)
            if parsed.scheme.lower() not in {"http", "https"} or not parsed.hostname:
                return
            host = parsed.hostname
        except ValueError:
            return
        entry = urls.setdefault(value, {
            "url": defang(value), "host": defang(host), "occurrences": [],
        })
        occurrence = {"part": part_number, "location": location}
        if occurrence not in entry["occurrences"]:
            entry["occurrences"].append(occurrence)

    # Explicit stack avoids recursive traversal and skips embedded-message bodies.
    stack = [message]
    while stack:
        part = stack.pop()
        part_count += 1
        if part_count > 1000:
            raise ValueError("Message exceeds the 1000-part analysis limit")
        number = part_count
        defects.extend(type(d).__name__ for d in part.defects)
        filename = part.get_filename()
        is_attached = (
            part.get_content_disposition() == "attachment"
            or filename is not None
            or part.get_content_maintype() == "message"
            or part.get_content_maintype() not in {"text", "multipart"}
        )
        if is_attached:
            payload = part.get_payload(decode=True)
            # message/rfc822 is parsed into nested messages; do not hash a
            # reserialization as though it were the original attachment bytes.
            attachments.append({
                "part": number,
                "filename": defang(filename or "(unnamed)"),
                "declared_content_type": part.get_content_type(),
                "decoded_size_bytes": len(payload) if payload is not None else None,
                "sha256": hashlib.sha256(payload).hexdigest() if payload is not None else None,
                "limitation": (
                    "Decoded bytes unavailable; embedded/multipart content not traversed or reserialized."
                    if payload is None else
                    "Declared MIME type only; file magic and payload not analyzed."
                ),
            })
            defects.extend(type(d).__name__ for d in part.defects)
            continue
        if part.is_multipart():
            children = part.get_payload()
            if isinstance(children, list):
                stack.extend(reversed(children))
            continue
        if part.get_content_type() not in {"text/plain", "text/html"}:
            continue
        payload = part.get_payload(decode=True)
        defects.extend(type(d).__name__ for d in part.defects)
        if payload is None:
            continue
        charset = part.get_content_charset() or "utf-8"
        try:
            body = payload.decode(charset, errors="replace")
        except LookupError:
            body = payload.decode("utf-8", errors="replace")
            defects.append("UnknownCharsetFallback")
        if "\ufffd" in body:
            defects.append("ReplacementCharactersInDecodedText")
        if part.get_content_type() == "text/html":
            parser = HTMLReferences()
            parser.feed(body)
            for tag, attribute, value in parser.references:
                html_references.append({
                    "part": number, "tag": tag, "attribute": attribute,
                    "value": defang(value),
                })
                add_url(value, number, f"{tag}.{attribute}")
            body = html.unescape(body)
        for match in URL_PATTERN.finditer(body):
            add_url(match[0], number, "text")

    headers = {
        name: [defang(str(v)) for v in message.get_all(name, [])]
        for name in HEADERS
    }
    return {
        "schema_version": 1,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "message_sha256": hashlib.sha256(raw).hexdigest(),
        "message_size_bytes": len(raw),
        "privacy": "PRIVATE: defanged evidence still requires manual PII/token review.",
        "headers": headers,
        "authentication": {
            "status": "not independently verified",
            "reported_headers_present": bool(message.get_all("Authentication-Results", [])),
            "note": "An absent header is not a fail. Establish receiver trust before using reported results.",
        },
        "urls": list(urls.values()),
        "html_references": html_references,
        "attachments": attachments,
        "mime_defects": sorted(set(defects)),
        "limitations": [
            "No network requests, DNS, authentication validation, reputation checks, or verdict.",
            "No HTML rendering, QR decoding, redirect expansion, attachment export, or execution.",
            "URL extraction is heuristic: relative URLs, CSS, scripts, obfuscation and non-HTTP schemes may need manual review.",
            "Text URL trailing punctuation may be trimmed; compare candidates against original evidence.",
            "HTML reference attributes are retained as text, including relative and non-HTTP references.",
            "Defanging is best effort, not anonymization; do not publish JSON without review.",
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message", type=Path, help="VM-only .eml path, or synthetic fixture")
    parser.add_argument("--output", type=Path, help="Private JSON path; refuses to overwrite an existing file")
    args = parser.parse_args(argv)
    try:
        with args.message.open("rb") as handle:
            raw = handle.read(MAX_BYTES + 1)
        result = extract_bytes(raw)
        serialized = json.dumps(result, indent=2, ensure_ascii=True) + "\n"
        if args.output:
            with args.output.open("x", encoding="utf-8") as handle:
                handle.write(serialized)
        else:
            sys.stdout.write(serialized)
    except (OSError, ValueError, RecursionError) as error:
        print(f"Analysis failed: {defang(str(error))}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
