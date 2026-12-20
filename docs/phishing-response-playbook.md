# Phishing Email Investigation and Response Playbook

**Owner:** ToniGift | **Version:** 1.0 | **Scope:** Tier 1 SOC-style static email triage in the isolated Phishing Analysis Lab.

## 1. Trigger and immediate safety

Use this playbook when a person reports a suspected phishing email, unsolicited attachment, suspicious payment request, or impersonation attempt. A report is an allegation, not a confirmed verdict.

- Do not follow links, scan QR codes with a phone, open attachments, reply, call a number in the message, or load remote images.
- Ask whether the recipient clicked, provided credentials or payment details, approved an MFA request, downloaded/opened a file, or replied. Record each response as yes, no, or unknown. Do not wait for forensic analysis if there is evidence of compromise.
- If this is a work account or device, notify its authorized security team and follow its procedures. Do not move corporate evidence into a personal lab without permission.
- For personal accounts, use the genuine service's website or app (not any contact details in the email) for account protection and reporting. Preserve the message before reporting it if safe and appropriate.

## 2. Acquire and preserve evidence

| Record | Capture |
| --- | --- |
| Case ID | Use a unique ID, e.g. PERSONAL-01 for a personally received message. |
| Intake | Received/reported time and analysis time in UTC; distinguish provider timestamps from analyst observations. |
| Evidence provenance | Original mailbox provider, export method, received date, acquisition time, and evidence filename. Do not publish mailbox identifiers. |
| Integrity | SHA256 of the acquired original `.eml` bytes; record any copy or redaction separately. |
| Exposure | Reported actions and whether incident response is required. |

Export the original message with full headers and MIME content, preferably `.eml`, using the provider's original-message export feature rather than forwarding, copying the body or taking only a screenshot. Save outside OneDrive and the repository. Do not open the exported file in a mail client. Acquire through a trusted environment; do not sign in to a personal mailbox from an evidence-bearing analysis guest. Transfer only the required original through a dedicated read-only transfer medium, then detach it. Keep the original and private logs in the guest; do not upload them to public repositories or external scanners.

Before static analysis, pass the host isolation audit (`python tools/check_vm.py`) and verify inside the Ubuntu guest that the network is disconnected. Do not enable clipboard, shared folders, guest file transfers or network access for convenience. See [VM setup](vm-setup.md).

Inside the guest, after acquisition (example filename; never overwrite existing evidence):

```bash
chmod 400 ~/lab-private/samples/personal-01.eml
sha256sum ~/lab-private/samples/personal-01.eml
cd ~/phishing-analysis-lab
python3 tools/triage_eml.py ~/lab-private/samples/personal-01.eml --output ~/lab-private/results/personal-01.json
python3 tools/review_eml.py ~/lab-private/samples/personal-01.eml --page summary
python3 tools/review_eml.py ~/lab-private/samples/personal-01.eml --page urls
```

Preserve the hash and provenance in a private evidence log. The parser is static; it does not fetch links, independently authenticate mail, or classify phishing. Its output can still contain personal information.

## 3. Investigate and record findings

| Stage | Analyst activity | Evidence in the case report |
| --- | --- | --- |
| Header analysis | Compare sender display name, From, Reply-To, Return-Path, Message-ID and trusted Received hops. Review receiver-reported SPF, DKIM, DMARC and alignment. | Defanged excerpts, discrepancies, trusted receiver and limitations; missing data is not a failure. |
| Social engineering | Identify claimed identity, lure, pressure, requested action and likely target. | Specific sanitized text and why it matters; distinguish observation from inference. |
| URL/QR review | Compare actual href with display text, note URL hosts, redirects advertised in text, tracking and QR content. Decode QR offline only. Never visit a destination. | Defanged indicators, link purpose, evidence ID; final landing page remains unknown unless independently established. |
| Attachment review | Record MIME part, declared type, filename, decoded size and SHA256. Use offline static tools for file type, metadata, macro/PDF indicators when applicable. Never execute. | Attachment inventory and hashes, tool observations, limitations. An absent attachment is an explicit finding. |
| Corroboration | From a separate clean environment, seek existing public records for non-sensitive indicators only. Check legitimate organizations via known contact channels. | Provider, lookup time, report date, result, reference and uncertainty. No hit is not a benign verdict. |

Follow the more detailed [triage checklist](../checklist/phishing-triage-checklist.md). Do not submit a full message, private attachment, or recipient-specific URL to third-party services. Do not initiate URL scans that could contact the attacker. Keep private output and any raw captures in the guest.

## 4. Decision and escalation

An analyst assigns a verdict based on evidence, not just a failed authentication check, known provider, urgency, or reputation score.

| Verdict | Meaning | Response |
| --- | --- | --- |
| Malicious | Evidence supports harmful social engineering or malicious delivery. | Report/quarantine through the provider or authorized SOC; escalate relevant user exposure. |
| Suspicious | Material concerns, but evidence is insufficient to confirm malice. | Avoid interactions, seek corroboration, and document uncertainty. |
| Benign | Independent evidence supports a legitimate message and requested action. | Record supporting evidence; do not declare safety solely from passing authentication or a clean scan. |
| Not assessed | Necessary investigation or evidence is still missing. | Keep the case open or record why analysis cannot proceed. |

Assign low, medium or high confidence with an explanation, a plausible alternative explanation, and the strongest unresolved gap. Map supported MITRE ATT&CK techniques only when the evidence warrants it. Do not equate a phishing attempt with a successful compromise.

## 5. Incident response by exposure

| Reported exposure | Recommended action (as applicable) |
| --- | --- |
| Received only | Preserve, report as phishing using the provider's controls, then remove according to retention needs. |
| Clicked | Stop interaction, close the page, record what happened, and consult the authorized security team if using a work device. Check account activity and device security where relevant. |
| Entered credentials or approved MFA | From a trusted device, use the legitimate service to change exposed credentials, sign out/revoke existing sessions where available, review account activity and recovery/MFA settings, and escalate. Change reused passwords too. |
| Opened suspicious file or executed content | Stop use of the affected device for sensitive activity, isolate it from networks if compromise is suspected, and seek incident-response assistance. Do not detonate the file in this lab. |
| Transferred money or disclosed payment details | Contact the bank or payment provider through a verified channel promptly; follow its fraud response process. |
| Unknown | Ask the recipient and record that exposure is not established; avoid claiming remediation has occurred. |

Recommendations are not completed actions. Record who performed an action, when, the observed result, and any escalation or follow-up.

## 6. Document, hand off and close

Create a separate sanitized case report using [the report template](../templates/report-template.md). The playbook describes the procedure; each report captures actual case evidence and results. Record:

1. Case summary, source provenance, original SHA256 and exposure assessment.
2. Header/authentication findings, the lure and requested action, URL/attachment findings, and redacted evidence references.
3. Defanged indicators with their roles; redact tokens, recipients and unique tracking data separately from defanging.
4. Verdict, confidence, rationale, alternative explanation, limitations, and supported technique mapping.
5. Recommended actions, actions actually performed (if any), and handoff or closure decision.

Use [the publication checklist](publishing.md) before sharing any report. Never publish raw mail, private headers, identifying screenshots, credentials or sensitive attachments. Do not add a pending or synthetic analysis to the completed real-case count. A personally acquired message should retain its distinct provenance and must not be presented as a collection sample.

**Close only when:** the original is preserved and hashed, exposure and scope are documented, relevant findings or limitations are recorded, a reasoned verdict is assigned or the inability to assess is explained, and the response/handoff is recorded.

### Worked investigation

[PERSONAL-01](../reports/received-emails/personal-01.md) applies this workflow to a personally received Gmail message: authenticated service notification, unsolicited financial lure, a link to a remotely offered PDF, no MIME attachments, a privacy-filtered hostname inventory, and a documented static-assessment verdict. Its [case-specific indicator register](../iocs/personal-01.csv) separates relevant evidence from shared infrastructure; the remote file was not downloaded and remediation was recommended, not claimed as executed.

## References

- [FTC: How to recognize and avoid phishing scams](https://consumer.ftc.gov/articles/how-recognize-avoid-phishing-scams)
- [FTC: What to do if you were scammed](https://consumer.ftc.gov/articles/what-do-if-you-were-scammed)
- [CISA: Phishing awareness](https://www.cisa.gov/sites/default/files/publications/NCSAM_Phishing_2020.pdf)
- [Local tool behavior and limitations](../tools/README.md)
