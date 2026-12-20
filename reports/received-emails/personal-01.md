# PERSONAL-01 - Unsolicited withdrawal lure delivered via SwissTransfer

**Status:** Complete - static Tier 1 assessment; remote payload and downstream destination unverified

**Evidence class:** Personally received email (Gmail)

**Analyst:** ToniGift

**Intake date:** 2026-12-19

**Analysis and recipient confirmation date:** 2026-12-20

**Source:** User-reported Gmail original-message export; the matching local Desktop file was used for evidence transfer. Receipt time, mailbox trust boundary, and export timestamp are not yet established. The uploaded copy was not independently byte-compared.

**Original local export SHA256:** `443ca06e48d733b10b6835858fa10c77793c2d2f9e1d37ed3d7ba5d6cd3d1e5a`

**Original size:** 15,509 bytes

## Summary

An unsolicited SwissTransfer notification claimed that USD 36,824.44 in rewards had been unlocked following a deposit agreement, and directed the recipient to a remote PDF and a second link allegedly containing withdrawal instructions. The recipient confirmed that they neither expected the transfer nor recognized the deposit agreement and did not follow its links or download its files. Gmail-reported SPF, DKIM and DMARC all passed for the service notification, demonstrating that sender-domain authentication does not rule out abuse of a legitimate service. The assessment is malicious financial social engineering, likely a scam; the remote file and final destination are unverified and no compromise was established.

## Evidence handling

- E01: Original local Gmail export; SHA256 calculated without opening or parsing the message.
- E02: Dedicated read-only evidence-transfer ISO containing a byte-identical copy, verified by extracting and comparing SHA256. Attachment to the VM's IDE optical drive was confirmed in the saved VM configuration on 2026-12-20.
- E03: Recipient-provided guest terminal screenshot (2026-12-20) shows successful read-only evidence import and SHA256 matching E01, at `~/lab-private/samples/personal-01.eml`.
- E04: Recipient-provided host audit screenshot (2026-12-20) shows all ten configured checks passing before restart, including no attached transfer ISO, no active network adapters, disabled clipboard and no shared folders. The guest reviewer's loopback-only check remains required before static analysis; these checks do not prove the message or guest safe.
- E05: Recipient-provided guest header-review screenshot (2026-12-20) shows only the loopback interface and the expected message hash. The screenshot contains private information; only sanitized observations are documented here.
- E06: Recipient-provided guest body/anchor review screenshot (2026-12-20) shows decoded text and HTML anchor destinations; the review displayed the first 1,800 of 1,982 text characters and the extracted anchor list. Recipient-specific values and transfer tokens are withheld from this report.
- E07: Direct live VirtualBox desktop capture (2026-12-20) shows `review_eml.py --page attachments` returning an empty list (`[]`), `MIME defects: none reported`, and the matching SHA256. The raw capture also contains private values in preceding terminal output and was not saved to the public repository.
- E08: Recipient-provided clean attachment-review screenshot (2026-12-20) independently displays the same empty list, no reported MIME defects, and matching hash without the earlier private body text or transfer identifiers. A native 1360 × 768 VirtualBox PNG of the clean terminal was saved and visually privacy-reviewed: [personal-01-attachments.png](../../docs/screenshots/personal-01-attachments.png).
- E09: Recipient-provided privacy-filtered URL host review screenshot (2026-12-20) shows ten URL candidate records containing six distinct hostnames; paths and recipient-specific transfer identifiers are not displayed. The matching native PNG was saved and visually privacy-reviewed: [personal-01-urls.png](../../docs/screenshots/personal-01-urls.png). A later unrelated terminal typo visible below the host list does not change the extracted results.
- E10: Recipient confirmation (2026-12-20): the transfer was not expected, the claimed deposit agreement was not recognized, and no link clicks or downloads from the transfer were reported.
- E11: Native VM screenshot of an offline privacy-filtered body excerpt (2026-12-20), retaining the actual reward amount, expiry, requested PDF/link interaction and original message hash while withholding the numeric user identifier and transfer paths. Visually reviewed: [personal-01-lure.png](../../docs/screenshots/personal-01-lure.png).
- E12: Native VM integrity recapture (2026-12-20), showing only loopback networking, matching original SHA256, 15,509-byte file size and read-only permission mode `400`. Visually reviewed: [personal-01-integrity.png](../../docs/screenshots/personal-01-integrity.png).
- E13: Native VM privacy-filtered header recapture (2026-12-20), showing original SHA256, From/Return-Path identity, subject/date, receiver-reported SPF, DKIM and DMARC passes, and the explicit Reply-To redaction. Visually reviewed: [personal-01-headers.png](../../docs/screenshots/personal-01-headers.png).
- E14: Actual host isolation-audit transcript captured from a fresh `check_vm.py` run (2026-12-20) using PowerShell `Tee-Object`. All ten checks passed. The saved UTF-16 transcript was converted to UTF-8 for portability without changing its text; verified against the displayed results: [personal-01-isolation-audit.txt](../../docs/personal-01-isolation-audit.txt). The host audit is retained as a text log instead of a separate image.

![Original email hash, size, read-only permissions and loopback network interface](../../docs/screenshots/personal-01-integrity.png)

![Offline MIME attachment review and matching message SHA256](../../docs/screenshots/personal-01-attachments.png)

![Offline privacy-filtered URL candidate host inventory](../../docs/screenshots/personal-01-urls.png)

## Header findings

![Offline header review and reported authentication results with Reply-To withheld](../../docs/screenshots/personal-01-headers.png)

| Field | Observation | Interpretation / limitation |
| --- | --- | --- |
| Subject | You have received a file via SwissTransfer | File-transfer notification theme. |
| Date | 2026-12-18 20:46:12 +0100 | Message Date header, not a separately verified receipt timestamp. |
| Visible From | SwissTransfer Infomaniak `<noreply[@]swisstransfer[.]com>` | Claimed service identity. |
| Return-Path | `noreply[@]swisstransfer[.]com` | Envelope identity matches the visible From domain. |
| Reply-To | `[local part withheld][@]gmail[.]com` | Replies go to a different mailbox, which could be the transfer sender or an untrusted party; not proof of phishing. |
| SPF | Pass, reported by `mx[.]google[.]com` for `noreply[@]swisstransfer[.]com` | Receiver reports that the connecting IP is authorized for the envelope domain. |
| DKIM | Pass for reported identities `@swisstransfer[.]com` and `@infomaniak[.]com` | Signatures were not independently verified. |
| DMARC | Pass, `header.from=swisstransfer[.]com`; policy reported as `p=REJECT; sp=REJECT` | Reported alignment supports the claimed sending-domain identity, not the safety of a specific file transfer. |
| Received chain | Not yet reviewed in full | No independently established trusted external hop. |

The Gmail export is consistent with receiver-reported authentication; no DNS or cryptographic revalidation was performed. [Infomaniak's official SwissTransfer help](https://www.infomaniak.com/en/support/faq/2557/swisstransfer-send-large-files-by-email-or-via-a-download-link) describes automatic download-link emails to recipients (consulted 2026-12-20). This supports a legitimate service-notification mechanism, but does not validate this specific transfer, the Reply-To mailbox, or the files. A potentially abusive transfer sent through a genuine service is distinct from forged sender-domain spoofing.

## Content, social engineering and URL findings

![Offline privacy-filtered financial-lure excerpt with personal identifier withheld](../../docs/screenshots/personal-01-lure.png)

| Observation | Analyst interpretation |
| --- | --- |
| Claim of unlocked rewards totaling USD 36,824.44 after a deposit agreement ends | Financial inducement: a large claimed benefit is used to motivate action. The recipient did not recognize the agreement or expect a transfer. No genuine deposit or balance has been established. |
| Numeric user ID and document name `Notification [identifier withheld].pdf` | Apparent personalization and administrative formality; neither proves a real account or financial entitlement. |
| Request to examine the PDF promptly and follow another link for the withdrawal procedure | Directed, multistage action: open a file from a trusted transfer service and navigate to an unseen destination. Potential downstream fraud or credential theft is an inference, not an observed outcome. |
| Transfer expiration shown as 2026-12-25 21:00 UTC+01:00 | Time pressure may reinforce the financial lure, although an expiry date is also normal for this service. |
| Body displays the Gmail mailbox seen in Reply-To | Consistent apparent originator identity distinct from the service's notification address. No mailbox ownership or relationship was verified. |
| Advertised 1 PDF, 145 KB | A claimed remote file. Offline MIME inventory returned an empty attachment list and no reported MIME defects, so there is no evidence of an attached PDF in the original email. No remote file bytes were acquired; true type, SHA256, embedded URL and behavior are unknown. |
| Standard warning about unexpected transfers and a report-transfer link | Consistent with a service-generated notification. The provider's warning does not validate the sender's custom message. |

| Displayed anchor / indicator | Defanged actual observed destination or role |
| --- | --- |
| Download file | `hxxps://www[.]swisstransfer[.]com/d/[transfer-token-withheld]` (specific file-transfer link; not visited) |
| Report this transfer | `hxxps://infomaniak[.]com/en/report_abuse?from=swisstransfer&url=[withheld]` (provider reporting link containing the specific transfer URL; not visited) |
| Sender mailbox link | `mailto:[local-part-withheld][@]gmail[.]com` (not contacted) |
| Infomaniak footer | `infomaniak[.]com`, `www[.]infomaniak[.]com`, `support[.]infomaniak[.]com` (contextual provider domains; not blocklist indicators) |

The download anchor points to the service's own domain, not an observed lookalike. The observed message does not expose the URL reportedly inside the PDF. No redirect, download, external scan, file-content inspection or compromise has been observed. Neither the service domain nor Gmail should be blocked wholesale on this evidence. Treat the full transfer token and reply address as private case-specific evidence.

### Offline URL host inventory (E09)

| Defanged host | URL candidate records | Observed role or limitation |
| --- | ---: | --- |
| `www[.]swisstransfer[.]com` | 1 | File-transfer download anchor. |
| `infomaniak[.]com` | 1 | Report-transfer anchor. |
| `www[.]infomaniak[.]com` | 3 | Provider website, knowledge base and legal references. |
| `support[.]infomaniak[.]com` | 1 | Customer support reference. |
| `storage5[.]infomaniak[.]com` | 3 | Additional provider-domain URL candidates; exact URL roles not established in the hostname-only output. |
| `mail[.]storage[.]infomaniak[.]com` | 1 | Additional provider-domain URL candidate; exact role not established. |
| **Total** | **10** | **Six distinct hostnames under two registered domain names.** |

[Infomaniak's official domain reference](https://www.infomaniak.com/en/support/faq/1751/infomaniak-company-ecosystem-identify-the-official-domains-used-by-services-and-tools), consulted 2026-12-20, identifies `infomaniak[.]com` as its main domain and `swisstransfer[.]com` as its transfer service. This supports the registered-domain context, not the safety of any particular URL, file or subdomain. No recipient-specific transfer URL was submitted to a reputation provider. See the [personal-case indicator register](../../iocs/personal-01.csv); shared service hosts are contextual rather than blocklist entries.

## Investigation findings

| Area | Status |
| --- | --- |
| Header and sender authentication analysis | Initial review complete; receiver reports SPF/DKIM/DMARC pass. Full Received chain and independent revalidation not performed. |
| Social engineering and requested action | Financial reward/withdrawal lure with instructions to obtain a PDF and follow its alleged link. Recipient explicitly confirmed no expected transfer or recognized deposit relationship. |
| URL/IOC and attachment review | Primary download and contextual anchors reviewed offline; 10 URL candidate records across 6 distinct hostnames. Attachment inventory is empty, with no reported MIME defects. The externally offered file was neither acquired nor inspected. |
| Independent corroboration | Official provider documentation confirms the notification workflow; no transfer, domain reputation, or landing-page check performed. |
| MITRE ATT&CK mapping | Provisional [T1566.002 - Spearphishing Link](https://attack.mitre.org/techniques/T1566/002/): the observed lure directs the recipient to a remote file via a link. An initial-access objective and payload behavior are unconfirmed, so this is a delivery-pattern analogy, not observed execution or compromise. T1566.001 is not supported because the PDF was not attached. |
| Recipient exposure | Recipient-reported no link clicks or file downloads from the message (2026-12-20). Other interaction, credential submission, and compromise have not been independently established. |

## Verdict and confidence

**Verdict:** Malicious financial social engineering - likely phishing/fraud lure delivered via a legitimate file-transfer notification.

**Confidence:** High for the deceptive financial lure and recommended containment; unknown for the remote PDF's contents, downstream site, attacker objective, and technical impact.

The strongest evidence is the substantial unexpected reward claim, the staged instructions to download a remote document and follow an unseen link, and the recipient's explicit denial of any expected transfer or recognized deposit agreement (E06, E10). A separate Gmail Reply-To identity adds an investigative lead but does not independently establish malicious intent. A misdirected legitimate notification remains theoretically possible; however, the recipient context and manipulative content support the high-confidence assessment. The legitimate-looking service domains and passing receiver-reported authentication do not validate the transfer's contents. The assessment does not establish a malicious PDF, criminal identity, credential theft, financial loss, or compromised system.

## Recommended response and handoff

1. Retain the intact original and private case-specific transfer URL and Reply-To value in the isolated lab under the evidence-handling procedure. Do not visit the transfer, obtain the offered PDF, follow alleged withdrawal links, or respond to the originator.
2. Use Gmail's [report phishing function](https://support.google.com/mail/answer/8253?hl=en) (message menu → Report phishing). If desired, report the specific transfer to Infomaniak using its [official abuse reporting page](https://www.infomaniak.com/en/report_abuse), reached independently rather than by following the message. Keep the token out of public reports and do not submit it to public URL scanners.
3. If investigating on behalf of an authorized organization, search related mail using the subject, unique transfer URL, originating mailbox and financial lure; avoid domain-wide blocks on Gmail, SwissTransfer or Infomaniak. Review other recipients' actual exposure before containment.
4. No link click or file download was reported, so account takeover, endpoint compromise, and financial loss are not established. If later evidence of credentials submitted, MFA approval, file execution or payment emerges, escalate promptly using the response actions in the [phishing response playbook](../../docs/phishing-response-playbook.md).

No mailbox report, quarantine, block, password reset, external scan, file download, or other operational remediation is claimed as performed. The record is complete for static email triage; escalation remains conditional on new evidence.

## Limitations

- The original export was preserved, imported and rehashed inside the offline guest. Gmail-reported SPF/DKIM/DMARC were reviewed but not independently revalidated; the full Received chain was not reviewed and the SMTP receipt timestamp was not separately established.
- Only observed decoded text, anchor destinations, MIME inventory and URL candidate hostnames were assessed. The transfer was not accessed; the purported PDF file type, contents, SHA256, embedded destination, and final behavior remain unknown.
- Exposure is recipient-reported, not independently verified against endpoint or account telemetry. There are no observed payload executions, credential submissions, successful fraud, or incidents of compromise.
- Supporting screenshots E03–E06 are referenced from the investigation session. The five native VM captures in this report are privacy-reviewed. The original host audit screenshot is corroborated by the actual fresh [text audit transcript](../../docs/personal-01-isolation-audit.txt); no separate public host-audit screenshot is claimed.

This separate personal case is not included in the twelve collection-based case slots; it is an additional completed real-world email investigation.
