# CASE-06 — Casino promo-code lure

**Status:** Complete — offline static investigation

**Evidence class:** Real-world collection email, recipient-anonymized by its source

**Analyst / analysis date:** ToniGift / 2026-12-31 UTC

**Source:** Phishing Pot pinned revision `9bd4695f987b79e67d72c3b274aa91458b041b52`; private candidate `/home/analyst/lab-private/samples/case-06.eml`; reviewed in the isolated guest.

**Acquired message SHA256:** `f539196ed30c62ade31e55f92849be2cb747e3e12d44da3c7e2746d963bee238`

## Summary

The message advertises a promo-code winner and directs the recipient to a casino-themed “Get Bonus” / “Claim Your Throne Now” flow. SPF is reported fail and the links point to `wizardstriker[.]com`; no QR code, attachment, or successful interaction was established.

## Header findings

| Field | Observation |
| --- | --- |
| From / Return-Path / Reply-To | From and Return-Path use `harper[.]thomas[@]ghjkgridironpicksin02[.]onmicrosoft[.]com`; Reply-To not present. |
| Date / subject | `Fri, 31 Jul 2026 12:44:40 -0700`; `Final update - Promo code winner - UNJ1 !` |
| SPF | Receiver header reports `fail`; sender IP `209[.]85[.]222[.]177` is not permitted for the envelope domain. |
| DKIM | Receiver header reports pass for `ghjkgridironpicksin02-onmicrosoft[.]com`; independently unverified. |
| DMARC | Receiver header reports `none`; receiver trust boundary was not independently established. |

## Indicators

| Type | Defanged value or SHA256 | Role / evidence reference |
| --- | --- | --- |
| message_sha256 | `f539196ed30c62ade31e55f92849be2cb747e3e12d44da3c7e2746d963bee238` | CASE-06-E01 integrity identifier |
| domain | `ghjkgridironpicksin02[.]onmicrosoft[.]com` | Envelope/sender context; CASE-06-E02 |
| domain | `wizardstriker[.]com` | Promotional href host; CASE-06-E02 |

## URL / attachment analysis

Offline review showed multiple defanged `wizardstriker[.]com` anchors with “Get Bonus” and “Claim Your Throne Now” text. No URL was opened, redirected, or reputation-checked. No QR code or MIME attachment was established in the captured summary; no content was executed.

## Evidence screenshot

![CASE-06 individual offline review capture](../../docs/screenshots/case06-review-full.png)

This full local capture is retained as case evidence and may contain raw header, URL and body details.

## Technique mapping

**T1566.002 — Spearphishing Link**, provisional. The message delivers a promotional link lure; credential theft, malware, and victim action are not established.

## Verdict and confidence

**Suspicious — high confidence in escalation; medium confidence in malicious intent.** The reward lure, sender context, and SPF failure support quarantine and search. A legitimate promotion remains a possible alternative.

## Recommended actions

Quarantine matching messages, search for the sender and `wizardstriker[.]com`, and ask recipients whether they clicked or entered information. No containment or external checks were performed.

## Evidence and limitations

CASE-06-E01 is the private candidate; CASE-06-E02 is `case06-review-summary.png` captured in the isolated VM. The planned QR-code classification was not supported by the observed evidence.
