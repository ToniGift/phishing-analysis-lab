# Phishing Analysis Lab

A SOC portfolio project by ToniGift covering email triage, evidence preservation, sender authentication review, social-engineering analysis, and concise handoffs to a Tier 2 analyst.

[Seven case reports](#completed-case-reports) · [Triage checklist](checklist/phishing-triage-checklist.md) · [Automated checks](https://github.com/ToniGift/phishing-analysis-lab/actions) · [Test-drive guide](docs/test-drive.md)

**Status: 7/12 real-world email investigations completed.** The seven published investigations contain three malicious social-engineering assessments and four suspicious assessments, including one likely unsolicited promotion where phishing remains unconfirmed. Five case slots remain pending. The separate synthetic demonstration and twelve automated synthetic scenarios do not count as real investigations.

## What this project demonstrates

- Preserve collection evidence, record its source revision, and calculate SHA256 hashes before analysis.
- Compare From, Return-Path, Reply-To, connecting-hop information, and receiver-reported SPF, DKIM and DMARC results.
- Read decoded MIME/HTML as text, compare actual hrefs with other URL candidates, and inspect attachment metadata without executing content.
- Explain a verdict using supporting evidence, an alternative explanation, confidence and explicit limitations.
- Recommend proportionate response actions and map only techniques supported by the evidence.
- Automate repeatable extraction and validate it with regression tests and end-to-end CLI scenarios.

This is a personal lab. It does not represent production incident response, confirmed compromise, malware detonation, or a claim that every collected message is malicious.

## Completed case reports

Case IDs retain their original triage numbering. Each report includes provenance, the acquired message hash, header findings, indicators, analysis, technique mapping, confidence and recommended actions.

| Case | Theme | Reported SPF / DKIM / DMARC | Verdict and confidence | Main finding |
| --- | --- | --- | --- | --- |
| [01](reports/case-01.md) | Crypto-wallet extension impersonation | none / fail / none | Suspicious; high | The actual Chrome Web Store href uses a different extension ID from the vendor-referenced wallet listing. |
| [02](reports/case-02.md) | Casino deposit promotion | fail / pass / none | Suspicious, likely unsolicited promotion; medium | Opaque tracking links and noise-like text warrant caution, but phishing is not established. |
| [04](reports/case-04.md) | Rituals gift-card lure | softfail / none / none | Suspicious; high | Sender, envelope and reply identities diverge; gift-card and footer links share an off-brand redirect host. |
| [07](reports/case-07.md) | Security-renewal callback lure | pass / pass / pass | Malicious social engineering, likely callback scam; high | Passing Gmail authentication does not authenticate the claimed support brand or service charge. |
| [08](reports/case-08.md) | Diplomatic-agent consignment pretext | fail / none / none | Malicious social engineering; high | An unsolicited cash-consignment story requests a home address and mobile number through an alternate reply address. |
| [11](reports/case-11.md) | Visa-themed prize registration | none / none / none | Suspicious; medium | Incomplete-looking sender fields and a recipient-tagged cloud-service URL need independent campaign verification. |
| [12](reports/case-12.md) | Parcel customs-fee lure | none / none / none | Malicious delivery-fee social engineering; high | UPS/FedEx branding conflicts, an unfinished deadline placeholder and off-brand links support the assessment. |

**Authentication caveat:** these results were read from recipient-anonymized collection copies. The original receiving trust boundary, historical DNS and cryptographic signatures were not independently validated. A reported `pass` does not prove a message is safe; an absent result is not automatically a failure.

[CASE-03](reports/case-03.md), [CASE-05](reports/case-05.md), [CASE-06](reports/case-06.md), [CASE-09](reports/case-09.md) and [CASE-10](reports/case-10.md) remain pending. Acquiring a candidate or filling in a template does not make an investigation complete.

## Evidence and screenshots

### Real case: static URL comparison

![Offline extraction of defanged URL candidates from CASE-01](docs/screenshots/case01-url-review.png)

The screenshot comes from the isolated Ubuntu VM during CASE-01 review. The extractor identifies an actual anchor destination and a separate store URL found in HTML text. Those are different kinds of evidence: a URL appearing in text is not necessarily the destination of a clickable element.

The actual href identifies extension `inophibkolocpigmkhllfkdkiccjpggg`. An independently located [OKX help page](https://www.okx.com/en-au/help/how-do-i-buy-nfts) identifies `mcohilncbfahbmgdjkbpemcciiolgcge` as its wallet extension. That supports the ID comparison; it does not establish what the other extension executes. The listing was not opened and no extension was installed.

### Offline workflow validation

![Synthetic regression and CLI tests inside the restored offline Ubuntu VM](docs/screenshots/offline-tests.png)

This earlier screenshot shows fifteen regression tests and twelve synthetic CLI scenarios passing after a clean snapshot restore. The guest interface listing shows loopback only. These are software-validation results, separate from the seven real-case verdicts.

Screenshots are retained evidence captures, not recreated scanner dashboards. Public material excludes recipient details, private routing values and sensitive tracking paths. Message-derived URLs and domains are defanged.

## Analysis workflow

1. **Acquire and preserve.** Selected `.eml` files were downloaded inside the Ubuntu guest from a pinned collection revision. Acquisition used temporary NAT; messages were not parsed during that stage. Original collection bytes were saved read-only with a private timestamp/hash manifest.
2. **Disconnect before review.** The network adapter and transfer media were removed before static review. Host sharing, clipboard, drag-and-drop, USB and remote display were disabled. Snapshots preserve a clean baseline and the guest-only evidence.
3. **Review headers with a trust boundary.** Compare sender identities, inspect Received entries and record reported authentication results. Earlier hops can be forged; collection anonymization can also limit later validation. Missing evidence is recorded explicitly.
4. **Inspect content as text.** Decode MIME transfer encodings and character sets, inspect the social-engineering request, compare hrefs with other URL candidates, and inventory attachments. No HTML rendering, link navigation, QR navigation, macros or attachment execution is required.
5. **Corroborate selectively.** CASE-01 uses an official vendor reference; CASE-04 includes contextual public reporting on the redirect domain. Those checks are distinguished from observations in the email and from any unperformed reputation checks.
6. **Write a defensible handoff.** Record the verdict, confidence, strongest evidence, an alternative explanation, relevant indicators and recommended next actions. ATT&CK mappings are provisional where intent or later behavior remains unconfirmed.

Source: [Phishing Pot at revision `9bd4695f987b79e67d72c3b274aa91458b041b52`](https://github.com/rf-peixoto/phishing_pot/tree/9bd4695f987b79e67d72c3b274aa91458b041b52). Each report names its exact source path and message SHA256. These hashes identify the acquired collection copies, which may differ from original transport messages because the collection anonymizes recipients.

## Findings and lessons

- **Authenticate the right identity.** CASE-07 reports SPF, DKIM and DMARC passes for Gmail while claiming a different support identity. Domain authentication and brand authorization are separate questions.
- **Inspect the specific destination.** A recognizable hosting provider, such as a browser-extension store or cloud platform, does not validate every listing, tenant or application it hosts.
- **Treat spam and phishing separately.** CASE-02 does not establish theft or malware. Its assessment preserves that uncertainty rather than inheriting the collection's label.
- **A link is not required.** CASE-07 solicits a callback; CASE-08 solicits an email reply with personal information.
- **A subject is not an attachment inventory.** CASE-07 mentions an attached document, but the MIME review found none. None of these seven messages contained attachments.
- **Defanging is not anonymization.** A defanged URL can still expose a recipient address, tenant identifier or tracking token. Some paths and identifiers are withheld from the public reports.
- **Recommendations are not completed actions.** Quarantine, mailbox searches, credential/session containment and fraud escalation are proposed according to exposure; no operational containment was performed in this lab.

## Tools and validation

| Component | Use in this project |
| --- | --- |
| Ubuntu 24.04 LTS in VirtualBox | Isolated guest, snapshots, guest-only evidence and offline review. |
| Python standard library | MIME parsing, header/URL extraction, message and decoded-attachment hashing, defanging and private text review. |
| Text editor and Xfce terminal | Inspection of decoded evidence without rendering the email. |
| file, ExifTool, oletools, PDFiD and pdf-parser | Installed and command-checked; attachment inspection with these tools is not claimed for these seven attachment-free messages. |
| Offline CyberChef | Available in the guest; its availability is not a claim that it was used in every case. |
| GitHub Actions | Windows/Ubuntu matrix on Python 3.10, 3.12 and 3.14; synthetic tests only. |
| VirusTotal, urlscan and AbuseIPDB | Planned enrichment. No uploads, new scans or provider verdicts are claimed in these seven reports. |

The extractor performs no network requests, independent SPF/DKIM/DMARC validation or automatic malicious/benign classification. Review [tool behavior and limitations](tools/README.md) and the [validation record](docs/validation.md).

## Run the harmless demonstration

Python 3.10+ is sufficient; the extraction tool has no third-party package dependencies.

```bash
python tools/check_lab.py
python tools/triage_eml.py examples/synthetic-message.txt
python tools/review_eml.py examples/synthetic-message.txt --page summary
```

The check command validates repository content, runs fifteen regression tests and exercises twelve generated synthetic messages. The [completed synthetic report](examples/demo-report.md) demonstrates the reporting format and is excluded from real-case totals.

For real evidence, use the isolated guest:

```bash
cd ~/phishing-analysis-lab
python3 tools/review_eml.py ~/lab-private/samples/case-01.eml --page summary
python3 tools/review_eml.py ~/lab-private/samples/case-01.eml --page urls
```

The private reviewer refuses real-evidence paths outside a Linux VirtualBox guest or when non-loopback network interfaces exist. Its output still requires manual privacy review before publication.

On the original Windows workstation, audit and launch the prepared VM with:

```powershell
python tools/check_vm.py
& .\infra\Start-Lab.ps1
```

Guest passwords and service credentials are stored outside this repository. For setup on another machine, follow the [VM guide](docs/vm-setup.md).

## Repository layout

```text
README.md
checklist/       Reusable phishing-triage procedure
reports/         Seven completed real-case reports and five pending records
iocs/            Curated indicators and message identifiers, with context
templates/       Case report and private evidence-log templates
examples/        Harmless synthetic message, extracted output and demo report
docs/            Setup, test drive, references, validation and screenshots
tools/           Offline extractor, private reviewer and verification commands
tests/           Synthetic parser regression tests
infra/           Clean guest setup and host launcher
.github/         Automated Windows/Ubuntu checks
```

The [indicator register](iocs/iocs.csv) is an investigation aid, not a ready-made blocklist. Shared providers and contextual sender infrastructure must not be blocked wholesale. A message hash identifies evidence bytes; it is not an attachment-malware verdict.

## Limits and further coverage

The seven reports are static assessments. Final landing pages, redirect chains, extension behavior, domain registration history, independent authentication verification and external scanner results remain unverified unless a report explicitly says otherwise. Historical messages may no longer lead to the same content.

Office-macro, PDF-payload and QR-code investigations are not represented in this completed set. They remain future coverage, rather than findings invented to match an initial plan.

Only sanitized reports, screenshots, scripts and defanged indicators are published. Raw emails, malicious attachments, private logs, credentials and VM images remain outside the public repository. See the [publication checklist](docs/publishing.md) and [reference documentation](docs/references.md).

## License

Original project code and documentation are available under the [MIT License](LICENSE). Third-party email content, third-party evidence and external assets retain their respective rights and are not licensed by this project.
