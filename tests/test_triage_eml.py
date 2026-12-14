"""Synthetic regression cases: never place real phishing evidence in tests."""

import hashlib
import importlib.util
import contextlib
import io
import tempfile
import unittest
from email.message import EmailMessage
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("triage_eml", ROOT / "tools" / "triage_eml.py")
triage = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(triage)


class TriageTests(unittest.TestCase):
    def test_synthetic_fixture_evidence(self):
        raw = (ROOT / "examples" / "synthetic-message.txt").read_bytes()
        result = triage.extract_bytes(raw)
        self.assertEqual(result["message_sha256"], hashlib.sha256(raw).hexdigest())
        self.assertTrue(result["authentication"]["reported_headers_present"])
        self.assertEqual(result["authentication"]["status"], "not independently verified")
        self.assertIn("spf=fail", result["headers"]["Authentication-Results"][0])
        self.assertIn("192[.]0[.]2[.]10", result["headers"]["Received"][0])
        self.assertEqual(len(result["urls"]), 3)
        self.assertTrue(any(x["tag"] == "img" for x in result["html_references"]))

    def test_missing_authentication_is_not_fail(self):
        result = triage.extract_bytes(b"From: test@example.invalid\r\n\r\nHello")
        self.assertEqual(result["headers"]["Authentication-Results"], [])
        self.assertFalse(result["authentication"]["reported_headers_present"])

    def test_decoded_attachment_hash_and_no_url_scan_inside_it(self):
        msg = EmailMessage()
        msg.set_content("Ordinary synthetic message")
        data = b"Harmless text attachment https://inside.example/ not body evidence\n"
        msg.add_attachment(data, maintype="application", subtype="octet-stream", filename="../../fake.pdf")
        result = triage.extract_bytes(msg.as_bytes())
        attachment = result["attachments"][0]
        self.assertEqual(attachment["sha256"], hashlib.sha256(data).hexdigest())
        self.assertEqual(attachment["decoded_size_bytes"], len(data))
        self.assertEqual(attachment["declared_content_type"], "application/octet-stream")
        self.assertEqual(result["urls"], [])

    def test_html_entities_and_quoted_printable(self):
        msg = EmailMessage()
        msg.set_content('<a href="https://target.example/a?x=1&amp;y=2">view</a>', subtype="html", cte="quoted-printable")
        result = triage.extract_bytes(msg.as_bytes())
        self.assertIn("hxxps://target[.]example/a?x=1&y=2", [x["url"] for x in result["urls"]])

    def test_duplicate_headers_preserved(self):
        raw = b"Received: from one.example\nReceived: from two.example\n\nHello"
        result = triage.extract_bytes(raw)
        self.assertEqual(len(result["headers"]["Received"]), 2)

    def test_unknown_charset_fallback(self):
        raw = b'Content-Type: text/plain; charset="imaginary-charset"\n\nhttps://target.example/'
        result = triage.extract_bytes(raw)
        self.assertIn("UnknownCharsetFallback", result["mime_defects"])
        self.assertEqual(len(result["urls"]), 1)

    def test_embedded_message_not_rehashed_or_traversed(self):
        inner = EmailMessage()
        inner.set_content("https://embedded.example/")
        outer = EmailMessage()
        outer.set_content("Outer body")
        outer.add_attachment(inner)
        result = triage.extract_bytes(outer.as_bytes())
        self.assertIsNone(result["attachments"][0]["sha256"])
        self.assertEqual(result["urls"], [])

    def test_defanging_and_control_characters(self):
        text = triage.defang("https://test.example/a user@test.example 192.0.2.1 2001:db8::1 \x1b[31m")
        self.assertNotIn("https://", text)
        self.assertIn("user[@]test[.]example", text)
        self.assertIn("192[.]0[.]2[.]1", text)
        self.assertIn("2001[:]db8[:][:]1", text)
        self.assertNotIn("\x1b", text)

    def test_relative_reference_retained_without_claiming_absolute_url(self):
        raw = b'Content-Type: text/html\n\n<form action="/login"><img src="cid:picture"></form>'
        result = triage.extract_bytes(raw)
        self.assertEqual(result["urls"], [])
        self.assertEqual(len(result["html_references"]), 2)

    def test_unnamed_inline_binary_is_preserved_as_attachment_evidence(self):
        raw = b"Content-Type: image/png\nContent-Transfer-Encoding: base64\n\nVEVTVA=="
        result = triage.extract_bytes(raw)
        self.assertEqual(len(result["attachments"]), 1)
        self.assertEqual(result["attachments"][0]["sha256"], hashlib.sha256(b"TEST").hexdigest())
        self.assertEqual(result["attachments"][0]["filename"], "(unnamed)")

    def test_malformed_attachment_encoding_records_defect(self):
        raw = b'Content-Type: application/octet-stream\nContent-Disposition: attachment\nContent-Transfer-Encoding: base64\n\nYWJj!'
        result = triage.extract_bytes(raw)
        self.assertEqual(result["attachments"][0]["sha256"], hashlib.sha256(b"abc").hexdigest())
        self.assertIn("InvalidBase64CharactersDefect", result["mime_defects"])

    def test_mime_part_limit(self):
        raw = (b'Content-Type: multipart/mixed; boundary="test"\n\n' +
               b'--test\nContent-Type: text/plain\n\nhello\n' * 1001 + b'--test--\n')
        with self.assertRaises(ValueError):
            triage.extract_bytes(raw)

    def test_latin1_and_rfc2231_filename(self):
        raw = (b'Content-Type: application/octet-stream\n'
               b"Content-Disposition: attachment; filename*=utf-8''caf%C3%A9.txt\n\ntraining")
        result = triage.extract_bytes(raw)
        self.assertEqual(result["attachments"][0]["filename"], "caf\u00e9[.]txt")

    def test_limit_rejects_oversized_message(self):
        with self.assertRaises(ValueError):
            triage.extract_bytes(b"a" * (triage.MAX_BYTES + 1))

    def test_cli_writes_json_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "result.json"
            fixture = ROOT / "examples" / "synthetic-message.txt"
            self.assertEqual(triage.main([str(fixture), "--output", str(target)]), 0)
            original = target.read_bytes()
            with contextlib.redirect_stderr(io.StringIO()) as errors:
                self.assertEqual(triage.main([str(fixture), "--output", str(target)]), 1)
            self.assertIn("Analysis failed:", errors.getvalue())
            self.assertEqual(target.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
