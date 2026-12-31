# Validation record

Date: 2026-12-14. Environments: Windows host with Python 3.12, local Ubuntu 24.04 LTS guest with Python 3.12.3, and hosted CI as recorded below. Only locally authored harmless synthetic data was used.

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

`python tools/check_lab.py` repeats the tests, verifies local report links and demo hashes, and validates the real-case IOC register schema. A GitHub Actions workflow runs Windows and Ubuntu on Python 3.10, 3.12 and 3.14. See the [published Actions runs](https://github.com/ToniGift/phishing-analysis-lab/actions) for the status of each exact commit.

Initial published commit `6536c42`: [all six matrix jobs passed](https://github.com/ToniGift/phishing-analysis-lab/actions/runs/49407140372). Each ran the fifteen regression tests and twelve CLI scenarios. This confirms hosted Windows/Ubuntu compatibility for those Python versions, separately from validation of the local VirtualBox guest.

The CLI also generated [synthetic demonstration output](../examples/demo-output.json), which was compared with the fixture and the report. These tests do not establish exhaustive parsing, safe detonation, external reputation, or independent email authentication.

## Local VirtualBox guest

- Fifteen regression tests and twelve synthetic CLI scenarios passed inside the guest. The extraction code and test cases matched the initial published runtime; later documentation records the completed setup.
- Tool command checks passed for `file`, ExifTool, olevba, PDFiD and pdf-parser. Xfce, LightDM and Epiphany were installed, along with an official offline CyberChef release.
- Guest versions observed: Python 3.12.3, file 5.45, ExifTool 12.76, Xfce 4.18, LightDM 1.30.0 and Epiphany 46.5. PDF source revision, CyberChef release metadata and the Python package inventory are retained inside the guest.
- The guest shut down cleanly after setup. A powered-off `clean-tools-installed` snapshot was saved and restored successfully.
- After restore, the guest booted with no network adapter and the Xfce graphical login and desktop were verified.
- `python tools/check_vm.py` passed all ten checks: clipboard, drag-and-drop, USB and remote display disabled; networking absent/disconnected; no shared folders or NAT forwarding; serial ports disabled; no setup ISO attached; baseline snapshot present.

The serial setup log was used only for clean provisioning and synthetic checks, then serial output was disabled before evidence acquisition. That setup-validation stage used no real emails. Real collection messages were subsequently acquired inside the guest for the case reports below; no message-derived destination or attachment was executed or submitted to an external provider.

The post-restore test command and loopback-only network state were captured directly from the VM on 2026-12-14:

![Synthetic tests passed inside the restored offline Ubuntu VM](screenshots/offline-tests.png)

## Seven real-case static investigations

On 2026-12-15, CASE-01, CASE-02, CASE-04, CASE-07, CASE-08, CASE-11 and CASE-12 were reviewed inside the offline guest. Their source revision and acquired-message SHA256 values are recorded in each report. These seven messages had no attachments; attachment-tool availability and synthetic attachment-hashing tests must not be presented as real malicious-attachment analysis.

The public [CASE-01 URL screenshot](screenshots/case01-url-review.png) shows defanged static evidence only. Recipient identities, private routing values and sensitive tracking strings are excluded from published evidence. All twelve collection case slots are now complete; their private screenshots remain outside the public repository pending privacy review.

Publication checks now require the README completion count to match completed reports, a valid 64-character message hash in every completed report, and consistency between report hashes and the indicator register.
