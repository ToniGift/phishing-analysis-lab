# Phishing Analysis Lab

**ToniGift | SOC Tier 1 portfolio**

Offline email forensics, evidence-led triage and incident-response documentation. Investigating real messages without executing attachments or visiting suspicious links.

[Investigations](reports/README.md) | [Evidence gallery](docs/evidence-gallery.md) | [Response playbook](docs/phishing-response-playbook.md) | [Lab & tooling](docs/lab-overview.md) | [Case review runbook](docs/case-review-runbook.md)

---

| Real emails assessed | Malicious lures | Suspicious assessments | Synthetic validation |
| :---: | :---: | :---: | :---: |
| **13** | **4** | **9** | **15 tests + 12 CLI scenarios** |

## Investigations

Two separate case series, with independent provenance and progress.

| [Personally received emails](reports/received-emails/README.md) | [Collection investigations](reports/collection-cases/README.md) |
| --- | --- |
| **1 completed personally received investigation** | **Status: 12/12 real-world email investigations completed** |
| Ongoing casebook of suspicious emails received in my own inbox. | Real-world messages acquired from the Phishing Pot collection. All twelve planned cases are complete. |
| [Browse personal cases](reports/received-emails/README.md) | [Browse collection cases](reports/collection-cases/README.md) |

### Featured: [PERSONAL-01 - SwissTransfer financial lure](reports/received-emails/personal-01.md)

An unsolicited Gmail notification claimed **USD 36,824.44** in unlocked rewards and instructed the recipient to retrieve a PDF and follow a second link. **Verdict: malicious financial social engineering, high confidence in the deceptive lure.**

| Authentication | URL inventory | MIME attachments | Exposure |
| --- | --- | --- | --- |
| SPF / DKIM / DMARC: pass (receiver-reported) | 10 candidates, 6 hosts | 0; remote PDF advertised | No clicks or remote downloads reported |

The original email was SHA256-verified in an isolated Ubuntu VM. The remote PDF and downstream destination were not accessed; no compromise is established.

[Full report](reports/received-emails/personal-01.md) | [Evidence screenshots](docs/evidence-gallery.md) | [Indicators](iocs/personal-01.csv)

## Explore the lab

| Investigation resources | Reproducible workflow |
| --- | --- |
| [Casebook](docs/casebook.md) - verdicts and cross-case lessons | [Response playbook](docs/phishing-response-playbook.md) - intake to closure |
| [Evidence gallery](docs/evidence-gallery.md) - genuine captures and audit | [Lab architecture](docs/lab-overview.md) - isolation and tools |
| [Indicator registers](iocs) - defanged observations, not a blocklist | [Triage checklist](checklist/phishing-triage-checklist.md) - repeatable analyst procedure |

## Try the lab

Run a harmless synthetic demonstration using Python 3.10+:

```bash
python tools/check_lab.py
python tools/triage_eml.py examples/synthetic-message.txt
```

[Setup & test drive](docs/test-drive.md) | [Example report](examples/demo-report.md) | [Validation history](docs/validation.md) | [CI checks](https://github.com/ToniGift/phishing-analysis-lab/actions)

---

**Scope and evidence safety:** Personal static-analysis lab, not a production incident-response engagement. Synthetic tests are excluded from real-case totals. Raw emails and private identifiers stay outside the public repository; only sanitized findings and privacy-reviewed evidence views are included. [Publication checklist](docs/publishing.md).

## License

Original project code and documentation are available under the [MIT License](LICENSE). Third-party email content, third-party evidence and external assets retain their respective rights and are not licensed by this project.
