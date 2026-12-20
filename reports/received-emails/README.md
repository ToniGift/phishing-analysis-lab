# Personally received email investigations

[Portfolio home](../../README.md) | [Casebook](../../docs/casebook.md) | [Collection investigations](../collection-cases/README.md)

A growing casebook of unsolicited or suspicious emails received directly in my own inbox and investigated in an isolated lab. Unlike the curated collection, these cases originate from actual messages received by the analyst. This series includes suspicious, malicious and benign findings where supported by evidence.

## Case register

**1 completed investigation.** New cases will retain independent IDs and their own evidence records.

| Case | Source | Lure | Verdict | Report and evidence |
| --- | --- | --- | --- | --- |
| PERSONAL-01 | Personal Gmail inbox | SwissTransfer withdrawal / financial-reward lure | Malicious social engineering; high confidence in deceptive lure | [Report](personal-01.md) / [Indicators](../../iocs/personal-01.csv) / [Evidence gallery](../../docs/evidence-gallery.md) |

## Add the next case

1. Assign the next unused identifier (`PERSONAL-02`, `PERSONAL-03`, etc.) and record the actual acquisition source and recipient exposure.
2. Preserve the original `.eml` privately, calculate its SHA256 and import it into the disconnected guest using the approved evidence workflow.
3. Follow the [investigation and response playbook](../../docs/phishing-response-playbook.md) and create a report using the [personally received email template](../../templates/received-email-template.md).
4. Store the sanitized report here, a separate `iocs/personal-XX.csv` register, and privacy-reviewed screenshots under `docs/screenshots/`. Keep case-specific data and limitations explicit.
5. Update the register, portfolio totals, and gallery. Run `python tools/check_lab.py` before sharing.

**Evidence boundary:** This folder contains reports, not the original email files. Raw emails, remote attachments, full transfer URLs, private addresses and unique account identifiers stay in private evidence storage, with working copies in the offline VM (`~/lab-private/samples/`). Never commit them to the public repository. [Publication checklist](../../docs/publishing.md).
