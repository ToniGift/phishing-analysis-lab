# CASE-11 — Visa-themed prize registration on a cloud-service URL

**Status:** Complete — static investigation; promotion authenticity unverified

**Evidence class:** Recipient-anonymized real-world collection email

**Analyst / date:** ToniGift, with analysis assistance / 2026-12-15 UTC

**Source:** [Pinned Phishing Pot revision](https://github.com/rf-peixoto/phishing_pot/tree/9bd4695f987b79e67d72c3b274aa91458b041b52), `email/sample-100.eml`; acquired inside the guest on 2026-12-15 UTC. Exact time is retained in the private manifest.

**Message SHA256:** `2c62400aa929004915ee79635364b9816c22a77061e7e2e61330c18b8bcb09be`

## Summary

A Portuguese-language message claims a Visa World Cup 2026 promotion with cash, dining and travel prizes. Its participation button leads to a Google Cloud Run service, while the sender/reply fields contain incomplete-looking domains and the URL embeds a recipient parameter.

## Header findings

| Item | Observation |
| --- | --- |
| From / Return-Path | Visa display name with a promotion-style single-label domain, rather than a normal fully qualified vendor mail domain. |
| Reply-To | A support address at a single-label `notificacoes` domain. |
| SPF | Reports `none`, connecting IP `95[.]179[.]194[.]86`. |
| DKIM / DMARC | Reports `none` / `none`. |

No independent sender ownership, original receiving trust or cryptographic authentication check was performed.

## Indicators and URL analysis

The observed host ends in `us-central1[.]run[.]app`, a shared cloud-service suffix. Sanitized representation: `hxxps://[service-name-redacted][.]us-central1[.]run[.]app/?cid=[recipient-redacted]`. The exact service identifier and collection URL remain in private evidence; this representation is not a complete actionable URL and the shared suffix is not a block indicator.

The body lists draw dates, prize tiers, official-looking terms/copyright text and a `Quero Participar` button. It is an invitation to register, not evidence that the recipient already won. The button's `cid` parameter includes the collection's anonymized recipient address, illustrating why even defanged URLs need privacy review. No attachments or MIME defects were reported. No landing page, redirect chain, reputation report or registration/DNS history was checked.

## Evidence screenshot

![CASE-11 individual offline review capture](../../docs/screenshots/case11-review-full.png)

This full local capture is retained as case evidence and may contain raw header and routing details.

## Technique mapping

Provisional **T1566.002 — Spearphishing Link**, limited to the suspected brand-impersonation/link-delivery pattern. Actual data harvesting or an adversarial endpoint is unconfirmed.

## Verdict and confidence

**Suspicious — medium confidence; promotion authenticity unverified.** Incomplete sender fields and off-brand, recipient-tagged routing justify investigation. A legitimate outsourced promotion is an alternative; using a cloud service or including promotional terms does not settle the verdict.

## Recommended actions and limitations

Validate the campaign using independently obtained vendor channels before allowing registration. Preserve the exact service URL privately for Tier 2 enrichment; do not block `run[.]app` globally. Ask whether the user supplied information or payment details. No containment actions were performed. E01: guest-only original/manifest. E02: offline header/body, URL and MIME review; service/recipient identifiers withheld publicly.
