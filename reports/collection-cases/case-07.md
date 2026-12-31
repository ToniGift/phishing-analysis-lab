# CASE-07 — Security-renewal callback lure without an attachment

**Status:** Complete — static investigation

**Evidence class:** Recipient-anonymized real-world collection email

**Analyst / date:** ToniGift, with analysis assistance / 2026-12-15 UTC

**Source:** [Pinned Phishing Pot revision](https://github.com/rf-peixoto/phishing_pot/tree/9bd4695f987b79e67d72c3b274aa91458b041b52), `email/sample-60.eml`; acquired on 2026-12-15 UTC inside the guest. Exact time is retained in the private manifest.

**Message SHA256:** `7344171a1de0ffd49981af160cee6da5574fb770086c398f6186d7bc279eba7b`

## Summary

A message using the display name `Geek Squad Service` claims an active security service costing $370.30 and asks recipients who did not authorize it to contact a supplied support number. Although the subject mentions an attached transaction document, the inspected MIME message contains no attachment and no URL.

## Header findings

| Item | Observation |
| --- | --- |
| Sender | Free Gmail address; local-part withheld. From and Return-Path match; Reply-To is not present. |
| SPF | Reported `pass`; connecting IP `74[.]125[.]230[.]193` is presented as a Google mail hop. |
| DKIM | Reported `pass`, signing domain `gmail[.]com`. |
| DMARC | Reported `pass` for `gmail[.]com`. This authenticates neither the Geek Squad brand nor the claimed service. |

Authentication is receiver-reported from an anonymized collection copy; signatures and the receiving trust boundary were not independently verified.

## Content and indicators

The body switches to generic “Cyber Security Support,” lists an active premium plan, and uses an unauthorized-charge concern to induce a callback. Message-supplied contact: `+1 (813) 543 3428` — not called or independently attributed. No attachments or MIME defects were reported; do not infer a PDF from the subject. Customer details, case identifiers and the physical footer address are withheld publicly.

## Evidence screenshot

![CASE-07 individual offline review capture](../../docs/screenshots/case07-review-full.png)

This full local capture is retained as case evidence and may contain raw header and routing details.

## Technique mapping

Parent **T1566 — Phishing**, as a provisional callback-lure mapping. [T1566.004](https://attack.mitre.org/techniques/T1566/004/) may become relevant if a call attempts system access; no voice interaction, remote tool installation or attachment delivery was observed.

## Verdict and confidence

**Malicious social engineering / likely callback scam — high confidence.** Brand/free-mail inconsistency, an unsolicited active-service claim and the cancellation callback pattern support this assessment. The claimed charge and any subsequent phone activity were not verified.

## Recommended actions and limitations

Quarantine matching messages and verify any real subscription through independently obtained vendor/account details. Ask whether the recipient called, disclosed information, installed software or authorized a payment; escalate according to the actual exposure. Do not block Gmail wholesale. No containment was performed. E01: preserved guest-only message/manifest. E02: offline header, body, anchor and attachment inventory. Reputation and phone ownership checks were not performed.
