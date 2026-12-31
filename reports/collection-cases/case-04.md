# CASE-04 — Rituals gift-card lure with inconsistent sender identities

**Status:** Complete — static investigation with contextual public-source check

**Evidence class:** Recipient-anonymized real-world collection email

**Analyst / date:** ToniGift, with analysis assistance / 2026-12-15 UTC

**Source:** [Pinned Phishing Pot revision](https://github.com/rf-peixoto/phishing_pot/tree/9bd4695f987b79e67d72c3b274aa91458b041b52), `email/sample-30.eml`; acquired inside the guest on 2026-12-15 UTC. Exact acquisition time is retained in the private manifest.

**Message SHA256:** `838f8bc2b572231862ebe4c7bc275bb608c247d211bcb5a0da54f2672971c8d4`

## Summary

A Dutch-language message uses Rituals customer-service branding and an Easter “crack the egg” offer for a €500 gift card. Its sender identities and link infrastructure are inconsistent with that presentation; a copied corporate footer does not establish authorization.

## Header findings

| Item | Observation |
| --- | --- |
| From | Rituals customer-service display name, with an unusual client-number-style domain; the identifier is withheld publicly. |
| Return-Path | `info[@]dutakatupmas[.]co[.]id`, different from the visible sender and retail brand. |
| Reply-To | `no-reply[@]team-rituals[.]nl`; different again. |
| SPF | Reports `softfail`, connecting IP `5[.]196[.]201[.]127`. |
| DKIM / DMARC | Reports `none` / `none`. |

These are collection-copy receiver assertions; original receiving trust and signatures were not independently verified. Domain age and ownership were not established.

## Indicators and content analysis

The actionable gift-card anchor and multiple navigation, account, privacy and unsubscribe labels all point to opaque paths at `byunmedia[.]com`. Public paths are withheld because tracking identifiers may be sensitive. The body mixes Dutch promotional text and German footer/navigation material, uses an Easter theme despite a July message date, and reproduces retail contact/footer details. The date/season mismatch is contextual, not conclusive. No attachments or MIME defects were reported.

On 2026-12-15, an independently located [public spam analysis dated 2026-11-24](https://www.severint.net/2026/11/24/spam-warnung-1-000-e-reise-geschenkt-jetzt-sichern/) described the same redirect host and manufactured sender styling in a different promotion. This is contextual corroboration only, not a verdict on this exact message. No destination was visited or submitted for scanning.

## Evidence screenshot

![CASE-04 individual offline review capture](../../docs/screenshots/case04-review-full.png)

This full local capture is retained as case evidence and may contain raw header and routing details.

## Technique mapping

Provisional **T1566.002 — Spearphishing Link**: retail-brand persuasion directs the recipient to an off-brand link. Credential collection and payment requests on the final destination are unknown.

## Verdict and confidence

**Suspicious — high confidence in escalation.** Sender/envelope/reply divergence and off-brand gift-card routing support caution. Affiliate marketing remains an alternative explanation until the brand independently confirms the campaign and the landing page is safely assessed.

## Recommended actions and limitations

Quarantine the campaign pending confirmation through an independently obtained retail channel. Search for the specific message/link context; do not follow its unsubscribe link or block broad providers indiscriminately. Ask whether any personal or payment information was entered. No response actions were performed. E01: guest-only original/manifest. E02: offline header/body/link/MIME review. E03: contextual public-source check; not VirusTotal or urlscan analysis.
