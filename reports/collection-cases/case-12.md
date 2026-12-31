# CASE-12 — Parcel customs-fee lure with conflicting carrier branding

**Status:** Complete — static investigation; landing page not visited

**Evidence class:** Recipient-anonymized real-world collection email

**Analyst / date:** ToniGift, with analysis assistance / 2026-12-15 UTC

**Source:** [Pinned Phishing Pot revision](https://github.com/rf-peixoto/phishing_pot/tree/9bd4695f987b79e67d72c3b274aa91458b041b52), `email/sample-110.eml`; acquired inside the guest on 2026-12-15 UTC. Exact time is retained in the private manifest.

**Message SHA256:** `5329b55b9607d5e996d232a028ea3b4e7a935fea61255298f28a6b6c52952c42`

## Summary

The sender display name is `UPS.`, but the German body demands customs payment and includes FAQ text referring to a FedEx app. It threatens return of the parcel, asks for address confirmation, and sends tracking/delivery-preference actions to an unrelated redirect host.

## Header findings

| Item | Observation |
| --- | --- |
| Sender | Random-looking local-part/domain rather than a recognizable carrier identity; withheld from the public report. |
| Return-Path / Reply-To | Empty envelope sender `<>`; malformed-looking `reply-` value. These are contextual anomalies, not a verdict by themselves. |
| SPF | Reports `none`; connecting IP `20[.]215[.]248[.]196` and HELO `fd9s[.]freediving[.]academy`. |
| DKIM / DMARC | Reports `none` / `none`; separate composite authentication reports failure. |

Original receiving trust and sender infrastructure were not independently verified.

## Indicators and URL analysis

Relevant intermediate host: `redirectoffertrack[.]com`. All observed delivery/tracking anchors use long opaque paths on that host; those paths and the parcel identifier are withheld publicly. The body contains a literal `[date]` placeholder in the payment deadline, adds a return-to-sender threat, and mixes UPS and FedEx branding. No attachments or MIME defects were reported. No redirect was expanded, payment page viewed, or URL submitted to a scanner; the final destination and fields collected remain unknown.

## Evidence screenshot

![CASE-12 individual offline review capture](../../docs/screenshots/case12-review-full.png)

This full local capture is retained as case evidence and may contain raw header and routing details.

## Technique mapping

**T1566.002 — Spearphishing Link**: a carrier-themed email directs the recipient to off-brand links in support of a fee/address-confirmation pretext. Card-data theft and successful user interaction are not established.

## Verdict and confidence

**Malicious delivery-fee social engineering — high confidence.** Conflicting carrier identities, unfinished deadline text, abnormal sender fields and the unrelated link destination support the verdict. Current domain ownership and landing-page behavior remain unverified.

## Recommended actions and limitations

Quarantine matching messages; validate any actual delivery through an independently obtained carrier channel. Determine whether the user visited, entered information or paid, then escalate proportionately. Search the specific redirect indicator with context; do not block broad shared cloud infrastructure based on the reported hop alone. No containment actions were performed. E01: preserved guest-only message/manifest. E02: offline header, body, anchor and attachment review; tracking identifiers and private details redacted.
