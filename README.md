# Phishing Analysis Lab

A SOC portfolio project by ToniGift: repeatable email triage, evidence-based verdicts, and concise handoffs to a Tier 2 analyst.

[Repository](https://github.com/ToniGift/phishing-analysis-lab) · [Automated checks](https://github.com/ToniGift/phishing-analysis-lab/actions) · [Test-drive instructions](docs/test-drive.md)

**Status: lab built and tested; 0/12 real-world email investigations completed.** The local Ubuntu VM and tools are installed; its clean snapshot was saved and restored, and the host isolation audit passed. One synthetic practice case is included separately. No live samples have been downloaded. Real-sample analysis and external reputation lookups are pending; no incident response actions have been performed.

## Start here

1. On the original workstation, use [the test-drive instructions](docs/test-drive.md) to launch the prepared VM. For a new machine, follow [the isolated Ubuntu VM setup](docs/vm-setup.md). Keep real samples off the host and outside this repository.
2. Read the [triage checklist](checklist/phishing-triage-checklist.md) and [synthetic practice report](examples/demo-report.md).
3. Test the dependency-free extraction tool with the harmless fixture:

   ```bash
   python tools/check_lab.py
   python tools/triage_eml.py examples/synthetic-message.txt
   ```

   See [the tool's behavior and limitations](tools/README.md) and [validation record](docs/validation.md). The verification command checks content, runs regression tests, and exercises the CLI with twelve harmless synthetic messages.

4. Inside the VM, follow [the first-case walkthrough](docs/first-case.md), then copy [the report template](templates/report-template.md) into a pending case.
5. Add verified, defanged indicators to [iocs/iocs.csv](iocs/iocs.csv). Follow [the publication checklist](docs/publishing.md) before pushing to GitHub.

## Methodology

Preserve and hash the original message; inspect MIME and headers offline; establish the receiving system's trust boundary; compare sender identities and authentication alignment; inspect social engineering, URLs, and attachment metadata; enrich with existing reputation reports; record evidence, confidence, limitations, and proportionate actions. The Python tool extracts evidence; it does not authenticate senders or decide whether a message is malicious.

All indicators from messages must be defanged in public reports. Public screenshots and evidence excerpts must remove recipient details, private routing information, account identifiers, and tokens. A defanged URL can still contain personal information.

## Case register

These are planned coverage targets, not findings. Replace a target when the selected sample supports a different classification. Do not invent a QR or BEC case to fill the table.

| Case | Planned coverage | Status | Verdict | Key indicator |
| --- | --- | --- | --- | --- |
| [01](reports/case-01.md) | Credential harvesting | Pending | Not assessed | Not collected |
| [02](reports/case-02.md) | Invoice/payment fraud | Pending | Not assessed | Not collected |
| [03](reports/case-03.md) | Fake delivery | Pending | Not assessed | Not collected |
| [04](reports/case-04.md) | Office attachment | Pending | Not assessed | Not collected |
| [05](reports/case-05.md) | PDF attachment | Pending | Not assessed | Not collected |
| [06](reports/case-06.md) | QR-code lure | Pending | Not assessed | Not collected |
| [07](reports/case-07.md) | BEC without a link | Pending | Not assessed | Not collected |
| [08](reports/case-08.md) | Shared-document lure | Pending | Not assessed | Not collected |
| [09](reports/case-09.md) | Account/security alert | Pending | Not assessed | Not collected |
| [10](reports/case-10.md) | Payroll/HR impersonation | Pending | Not assessed | Not collected |
| [11](reports/case-11.md) | Redirect/short-link lure | Pending | Not assessed | Not collected |
| [12](reports/case-12.md) | Additional distinct technique | Pending | Not assessed | Not collected |

## Tools

- Python 3.10+ and the standard library: local MIME parsing, header extraction, URL collection, SHA256 hashes, and defanging.
- Installed VM tools: text editor, `file`, ExifTool, oletools, Didier Stevens' PDF tools, offline CyberChef, and an Xfce desktop with Epiphany for local browsing.
- Planned enrichment: VirusTotal hash lookups, existing urlscan reports, domain registration/DNS lookups, and AbuseIPDB when an external IP merits investigation. No API credentials are required by this repo.

## Layout

```text
checklist/       Repeatable triage procedure
docs/            VM setup, first investigation, publishing, references, CV wording
examples/        Harmless synthetic fixture and a completed demonstration report
infra/           Clean guest provisioning and host launcher
iocs/            Real-case indicators only (empty until investigated)
reports/         12 pending real-case records
templates/       Report and private evidence-log templates
tests/           Parser regression tests using synthetic data
tools/           Offline extraction tool
```

## Current learning notes

- Authentication results need a trusted source; a header saying `pass` is not independent validation.
- Defanging reduces accidental clicks but does not anonymize evidence.
- Extracting a link or hashing an attachment is not a reputation verdict.
- Synthetic exercises demonstrate workflow; they are not real-world investigations.

After each real case, add one concrete finding and one limitation here. Use [the CV entry](docs/cv-entry.md) that matches the actual completion state.

## References

See [sources and tool documentation](docs/references.md). No malicious artifacts are distributed. Source collection licenses and privacy requirements still apply to any excerpts you publish.
