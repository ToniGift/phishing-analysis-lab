# Investigation casebook

[Portfolio home](../README.md) | [Evidence gallery](evidence-gallery.md) | [Response playbook](phishing-response-playbook.md)

## Portfolio snapshot

| Completed real investigations | Malicious social engineering | Suspicious | Pending collection cases |
| :---: | :---: | :---: | :---: |
| **13** | **4** | **9** | **0** |

Synthetic tests and demonstrations are not counted as investigations.

## Investigation series

| Series | Progress | Provenance |
| --- | --- | --- |
| [Personally received emails](../reports/received-emails/README.md) | 1 completed; ongoing | Messages received in my own inbox, with original export provenance. |
| [Collection investigations](../reports/collection-cases/README.md) | 12 of 12 completed | Curated real-world samples from a pinned Phishing Pot revision. |

**Featured case:** [PERSONAL-01](../reports/received-emails/personal-01.md) documents a deceptive financial lure delivered through an authenticated file-transfer notification. [View evidence](evidence-gallery.md) and [indicators](../iocs/personal-01.csv).

## Cross-case lessons

- **Authentication is not authorization.** CASE-07 and PERSONAL-01 show that a receiver-reported authentication pass does not make the claimed support service or transfer request trustworthy.
- **Shared infrastructure is contextual.** A browser-extension store, cloud application or file-sharing service can host an unsafe item. Examine the specific destination rather than block the provider wholesale.
- **Verify the MIME inventory.** CASE-07 and PERSONAL-01 mention a document without including an email attachment. A remote file is a separate, unverified evidence object.
- **Social engineering does not require malware or a hyperlink.** Callback requests and replies asking for personal information are important delivery patterns (CASE-07, CASE-08).
- **Suspected phishing and unsolicited marketing are not interchangeable.** CASE-02 preserves this uncertainty.
- **Defanging is not anonymization.** Case-specific addresses and tracking identifiers must be separately withheld.

[Collection indicator register](../iocs/iocs.csv) · [Personal-case indicator register](../iocs/personal-01.csv) · [Publication checklist](publishing.md)

All verdicts are static analyst assessments. Receiver-reported authentication is not independently revalidated; where mail routing, remote files, redirects or external reputation are unavailable, the individual report states that limitation. No production compromise or completed operational containment is claimed.
