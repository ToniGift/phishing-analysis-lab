# Collection investigations

[Portfolio home](../../README.md) | [Casebook](../../docs/casebook.md) | [Personally received emails](../received-emails/README.md)

Real-world phishing and suspicious-email samples acquired from the Phishing Pot collection for offline analysis. These are separate from messages received directly by the analyst.

## Case register

**12 completed / 12 planned.** Case IDs retain their original intake numbers. Each report documents its source, acquired-message hash, header observations, relevant indicators, reasoning, confidence, limitations and recommended response actions. The repeatable procedure is documented in the [case review runbook](../../docs/case-review-runbook.md).

| Case report | Lure or theme | Reported SPF / DKIM / DMARC | Verdict · confidence | Main evidence |
| --- | --- | --- | --- | --- |
| [CASE-01](case-01.md) | Crypto-wallet extension impersonation | none / fail / none | Suspicious · high | Actual browser-extension href points to an ID different from the vendor reference. |
| [CASE-02](case-02.md) | Casino deposit promotion | fail / pass / none | Suspicious, likely unsolicited promotion · medium | Tracking links and unusual text merit caution; phishing is not established. |
| [CASE-04](case-04.md) | Gift-card lure | softfail / none / none | Suspicious · high | Sender, envelope and reply identities diverge; multiple links share an off-brand redirect host. |
| [CASE-07](case-07.md) | Security-renewal callback | pass / pass / pass | Malicious social engineering · high | Gmail authentication does not authenticate the claimed support brand or service charge. |
| [CASE-08](case-08.md) | Diplomatic consignment pretext | fail / none / none | Malicious social engineering · high | Unsolicited cash offer requests personal information through a different reply address. |
| [CASE-11](case-11.md) | Visa-themed prize registration | none / none / none | Suspicious · medium | Sender fields and a recipient-tagged cloud-service URL need independent verification. |
| [CASE-12](case-12.md) | Parcel customs-fee lure | none / none / none | Malicious delivery-fee lure · high | Conflicting shipping brands, unfinished deadline text and off-brand links support the assessment. |
| [CASE-03](case-03.md) | Casino free-spins promotion | fail / pass / none | Suspicious · medium-high | Reward bait, SPF failure and promotional links warrant escalation. |
| [CASE-05](case-05.md) | Casino free-chance promotion | fail / pass / none | Suspicious · medium-high | Reward bait, SPF failure and promotional links warrant escalation. |
| [CASE-06](case-06.md) | Casino promo-code lure | fail / pass / none | Suspicious · medium-high | Reward bait, SPF failure and promotional links warrant escalation. |
| [CASE-09](case-09.md) | Casino free-spins promotion | pass / pass / none | Suspicious · medium-high | Reward bait and promotional links warrant escalation; SPF assertions conflict. |
| [CASE-10](case-10.md) | Casino golden-balls promotion | fail / pass / none | Suspicious · medium-high | Reward bait, SPF failure and promotional links warrant escalation. |

**Pending:** None. Pending templates and collected but unassessed candidates do not count as complete reports.

**Provenance:** [Phishing Pot collection, pinned revision `9bd4695f987b79e67d72c3b274aa91458b041b52`](https://github.com/rf-peixoto/phishing_pot/tree/9bd4695f987b79e67d72c3b274aa91458b041b52). Each curated report identifies its exact source path and acquired-message SHA256. These collection copies are recipient-anonymized; they are not necessarily byte-identical to original transport messages. PERSONAL-01 has separately documented Gmail export provenance.

[Collection indicator register](../../iocs/iocs.csv) | [Evidence gallery](../../docs/evidence-gallery.md) | [Investigation playbook](../../docs/phishing-response-playbook.md)
