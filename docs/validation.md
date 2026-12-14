# Validation record

Date: 2026-12-14. Environment: Windows host, Python 3.12. Only locally authored harmless synthetic data was used. Ubuntu execution has not yet been verified.

Command: `python -m unittest discover -s tests -v`

15 regression tests passed on the host, covering:

- Fixture hash, URL extraction, image references and reported header presence.
- Missing authentication headers without converting absence to failure.
- Decoded attachment hashes and exclusion of attachment contents from body URLs.
- HTML entities and quoted-printable transfer encoding.
- Preservation of duplicate Received headers.
- Unknown charset fallback.
- Attached email exclusion and null hash when exact decoded bytes are unavailable.
- URL/email/IPv4/IPv6 display defanging and control-character escaping.
- Relative HTML references without inventing absolute URLs.
- Oversized input rejection.
- CLI JSON output and refusal to overwrite existing files.
- Unnamed inline binary parts, malformed base64 evidence, MIME part limits, and encoded attachment names.

`python tools/smoke_test.py` also passed twelve synthetic end-to-end CLI scenarios, including credential and delivery lures, a payment-only BEC pattern, declared-versus-actual attachment type limitations, a QR-image placeholder, display text versus href, a tracking image, untrusted authentication passes, base64 text, a short link, and an ordinary message. These are parser exercises, not twelve investigations or automated phishing verdicts.

`python tools/check_lab.py` repeats the tests, verifies local report links and demo hashes, and validates the real-case IOC register schema. A GitHub Actions workflow is configured for Windows and Ubuntu on Python 3.10, 3.12 and 3.14; those hosted runs have not happened because the repository is not published.

The CLI also generated [synthetic demonstration output](../examples/demo-output.json), which was compared with the fixture and the report. These tests do not establish exhaustive parsing, safe detonation, external reputation, or independent email authentication.
