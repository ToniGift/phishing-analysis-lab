# Lab and analysis workflow

[← Portfolio home](../README.md) · [Casebook](casebook.md) · [Evidence gallery](evidence-gallery.md) · [Response playbook](phishing-response-playbook.md)

## Architecture

The lab separates acquisition, offline investigation and public documentation. VirtualBox and an Ubuntu guest provide an isolated workspace for static email analysis; privacy-reviewed findings and screenshots are the only evidence views retained in the public portfolio.

| Environment | Responsibility |
| --- | --- |
| Clean acquisition environment | Obtain the original collection sample or personally received email export; record provenance and calculate the SHA256. |
| Isolated Ubuntu 24.04 LTS guest | Read-only original evidence, network disconnected, no shared clipboard/file transfers/folders or drag-and-drop; no attachment execution or link navigation. |
| Analysis tools | Decode and inspect MIME, headers, URL candidates, HTML anchors and attachments as text; record limitations explicitly. |
| Portfolio repository | Sanitized reports, contextual indicator registers, privacy-reviewed evidence views, tooling and synthetic validation. Raw evidence stays private. |

**Configuration and reproducibility:** [VM setup](vm-setup.md) · [Test-drive guide](test-drive.md) · [Host isolation audit from PERSONAL-01](personal-01-isolation-audit.txt)

## Investigation lifecycle

**Intake → Preserve → Isolate → Analyze → Corroborate → Decide → Document**

| Stage | Output |
| --- | --- |
| Intake | Recipient exposure, scope and case ID; no assumed compromise. |
| Preserve | Original bytes, provenance, SHA256, acquisition date and read-only evidence. |
| Isolate | VM audit, disconnected networking, detached transfer media and guest loopback-only verification. |
| Analyze | Sender/authentication review, decoded content, social-engineering request, URL candidates and attachment inventory. |
| Corroborate | Known legitimate vendor references and relevant existing public records, with timestamps and limitations. No sensitive URL submissions or navigation to suspect destinations. |
| Decide | Reasoned verdict, confidence, alternative explanation and evidence-supported or provisional technique mapping. |
| Document | Case report, relevant indicators, genuine privacy-reviewed evidence, recommended response and verified actions if any. |

Use the [Phishing Email Investigation and Response Playbook](phishing-response-playbook.md) for the full repeatable procedure, [triage checklist](../checklist/phishing-triage-checklist.md) for hands-on review, and [case report template](../templates/report-template.md) to create a new case.

## Tooling and verified scope

| Component | Purpose and use |
| --- | --- |
| Ubuntu 24.04 LTS in VirtualBox | Isolated static analysis, clean snapshot baseline, read-only evidence workflow. |
| Python standard library | MIME parsing, duplicate-header review, URL extraction, SHA256 hashes, defanging and private text review. |
| Xfce terminal and text editor | Inspect decoded evidence without rendering the message. |
| `file`, ExifTool, oletools, PDFiD and pdf-parser | Installed and command-checked. No MIME attachment was present in the eight completed messages; no remote PDF analysis is claimed. |
| Offline CyberChef | Available in the guest; usage is not claimed for every case. |
| GitHub Actions | Synthetic regression and CLI checks across the configured Windows/Ubuntu Python matrix. |
| VirusTotal, urlscan and AbuseIPDB | Planned enrichment. No uploads, new scans, or external provider verdicts are claimed for the eight completed investigations. |

[Extractor reference and limitations](../tools/README.md) · [Validation record](validation.md) · [Reference documentation](references.md)

## Try it safely

Python 3.10+ and its standard library are sufficient for the harmless demonstration. Run from the repository root:

```bash
python tools/check_lab.py
python tools/triage_eml.py examples/synthetic-message.txt
python tools/review_eml.py examples/synthetic-message.txt --page summary
```

The validation command checks content links and report/indicator consistency, runs 15 regression tests and exercises 12 generated synthetic CLI scenarios. The [example report](../examples/demo-report.md) demonstrates the reporting format and is excluded from real-case totals.

### Original workstation launcher

For real evidence, pass the host isolation audit before starting the lab:

```powershell
python tools/check_vm.py
.\infra\Start-Lab.ps1
```

Then inside the offline Ubuntu guest, only on the preserved local sample:

```bash
cd ~/phishing-analysis-lab
python3 tools/review_eml.py ~/lab-private/samples/personal-01.eml --page summary
python3 tools/review_eml.py ~/lab-private/samples/personal-01.eml --page urls
python3 tools/review_eml.py ~/lab-private/samples/personal-01.eml --page attachments
```

The original sample is intentionally not distributed. The private reviewer checks for a Linux VirtualBox guest and loopback-only networking; output still requires manual privacy review. Use the [VM setup guide](vm-setup.md) to recreate the environment and the [test-drive guide](test-drive.md) to verify the installation.

## Repository map

| Path | Contents |
| --- | --- |
| [Personally received reports](../reports/received-emails/README.md) | Ongoing investigations of emails received directly by the analyst |
| [Collection reports](../reports/collection-cases/README.md) | Seven completed collection reports and five pending records |
| [Indicator registers](../iocs) | Case-specific observations and contextual infrastructure; not a blocklist |
| [Checklist](../checklist) and [templates](../templates) | Reusable triage, case report and evidence-log formats |
| [Examples](../examples) | Harmless synthetic demonstration |
| [Documentation](.) and [screenshots](screenshots) | Playbook, setup, validation, references and privacy-reviewed evidence |
| [Tools](../tools) and [tests](../tests) | Offline extraction, private reviewer, consistency checker, synthetic parser tests |
| [Infrastructure](../infra) and [CI](../.github/workflows) | Guest setup, audited launcher, synthetic CI checks |

## Scope and ethics

This is a personal SOC-style lab, not a production incident-response engagement, malware detonation environment, or proof of confirmed compromise. Findings are static analyst assessments. Receiver-reported authentication is not independently revalidated; unobserved routing, remote files, redirects, landing pages and reputation are identified as limitations. Recommendations are not claims of performed containment.

Raw emails, credentials, recipient identifiers, sensitive transfer tokens, private evidence logs and VM hard-disk images must stay outside the public repository. Genuine captures are privacy-reviewed. Before staging or sharing files, use the [publication checklist](publishing.md). For portfolio-ready wording that accurately reflects the verified work, see [CV guidance](cv-entry.md).
