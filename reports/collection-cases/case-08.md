# CASE-08 — Diplomatic-agent pretext requesting contact information

**Status:** Complete — static investigation

**Evidence class:** Recipient-anonymized real-world collection email

**Analyst / date:** ToniGift, with analysis assistance / 2026-12-15 UTC

**Source:** [Pinned Phishing Pot revision](https://github.com/rf-peixoto/phishing_pot/tree/9bd4695f987b79e67d72c3b274aa91458b041b52), `email/sample-70.eml`; acquired inside the guest on 2026-12-15 UTC. Exact acquisition time is retained privately.

**Message SHA256:** `758430264f14ab630ec4ca9c233e96a97056650ef5be31cc486f1d6d68e82574`

## Summary

The writer claims to be an IMF diplomatic agent at an airport with a $10.5 million cash consignment. The requested next step is a reply confirming the recipient's home address and mobile phone number; no link or attachment is present.

## Header findings

| Item | Observation |
| --- | --- |
| From / Return-Path | An organizational address at `postfiji[.]com[.]fj`; personal local-part withheld. The claimed diplomatic identity is not established by that domain. |
| Reply-To | A different Gmail address; local-part withheld publicly. The body repeats this alternate contact. |
| SPF | Reports `fail`, connecting IP `109[.]202[.]24[.]152`. |
| DKIM / DMARC | Reports `none` / `none`; no signature validation was performed. |

The reported connecting hop and receiving trust boundary were not independently established. The organizational mailbox could be spoofed, abused or compromised; none of those mechanisms is proven here.

## Content and indicators

The unusually large unsolicited cash consignment, claimed institutional authority, imminent door-step delivery and request for private contact details form a coherent fraud pretext. The body adds urgency by claiming it may deliver to the wrong address. No URL, attachment or MIME defect was reported. This is a diplomatic/consignment fraud pattern; it is not evidence that a business mailbox was compromised.

## Evidence screenshot

![CASE-08 individual offline review capture](../../docs/screenshots/case08-review-full.png)

This full local capture is retained as case evidence and may contain raw header and routing details.

## Technique mapping

Provisional parent [**T1598 — Phishing for Information**](https://attack.mitre.org/techniques/T1598/): the observed request is for actionable personal information through an email exchange. No link/attachment subtechnique or actor attribution is assigned; a later cyber-intrusion objective is unknown.

## Verdict and confidence

**Malicious social engineering / consignment-fraud pretext — high confidence.** Implausible unsolicited funds, unverifiable authority and the address/phone request support the verdict. Actual payment demands, identity theft or compromise were not observed.

## Recommended actions and limitations

Do not reply with personal information or use the supplied contact details. Search for related wording and the exact sender/reply addresses in private evidence; confirm whether any information or money was provided and escalate through the organization's fraud process if needed. Avoid blocking an entire legitimate mail provider or organization on one message. No response actions were performed. E01: guest-only original/manifest. E02: offline header/body and MIME inventory; no external enrichment.
