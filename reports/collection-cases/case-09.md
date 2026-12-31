# CASE-09 — Casino free-spins promotion

**Status:** Complete — offline static investigation

**Evidence class:** Real-world collection email, recipient-anonymized by its source

**Analyst / analysis date:** ToniGift / 2026-12-31 UTC

**Source:** Phishing Pot pinned revision `9bd4695f987b79e67d72c3b274aa91458b041b52`; private candidate `/home/analyst/lab-private/samples/case-09.eml`; reviewed in the isolated guest.

**Acquired message SHA256:** `1a61bb308f4c4a23e86f59e5c1c6a8d9271a65a59706ddabf676e727d28fe6fe`

## Summary

The message asks a question about 400 free spins and promotes “SPINRISE” / “CANADA PREMIUM” content. Receiver headers report SPF pass and DKIM pass but also show a contradictory Received-SPF none assertion; the casino links are suspicious, while no account compromise or victim action was observed.

## Header findings

| Field | Observation |
| --- | --- |
| From / Return-Path / Reply-To | From `♦♦Spinrise Bonus Inside♦♦ <dakota[.]campbell[@]ezagameraosin02[.]onmicrosoft[.]com>`; Return-Path uses the same address; Reply-To not present. |
| Date / subject | `Mon, 06 Jul 2026 17:28:33 -0700`; `Quick question about your 400 free spins` |
| SPF | Authentication-Results reports pass for sender IP `209[.]85[.]160[.]49`, while Received-SPF reports none. These are receiver assertions and are not independently reconciled. |
| DKIM | Receiver header reports pass for `ezagameraosin02-onmicrosoft[.]com`; independently unverified. |
| DMARC | Receiver header reports `none`; alignment and trust boundary were not independently established. |

## Indicators

| Type | Defanged value or SHA256 | Role / evidence reference |
| --- | --- | --- |
| message_sha256 | `1a61bb308f4c4a23e86f59e5c1c6a8d9271a65a59706ddabf676e727d28fe6fe` | CASE-09-E01 integrity identifier |
| domain | `ezagameraosin02[.]onmicrosoft[.]com` | Envelope/sender context; CASE-09-E02 |
| domain | `hoopsgamezone[.]com` | Promotional href host; CASE-09-E02 |

## URL / attachment analysis

Offline review showed multiple defanged `hoopsgamezone[.]com` anchors for “SPINRISE”, “CANADA PREMIUM”, and “Claim Free Spins”. No URL was opened or reputation-checked. No MIME attachment was established in the captured summary; no content was executed.

## Evidence screenshot

![CASE-09 individual offline review capture](../../docs/screenshots/case09-review-full.png)

This full local capture is retained as case evidence and may contain raw header, URL and body details.

## Technique mapping

**T1566.002 — Spearphishing Link**, provisional. The observed delivery is a reward/promotion link lure; credential theft and victim action are not established.

## Verdict and confidence

**Suspicious — medium-high confidence in escalation; medium confidence in malicious intent.** The reward bait and opaque promotional host warrant quarantine and search. The contradictory receiver SPF assertions limit confidence in transport conclusions.

## Recommended actions

Quarantine matching messages, search for the sender and `hoopsgamezone[.]com`, and ask recipients whether they clicked or supplied information. Preserve the original message. No containment or external checks were performed.

## Evidence and limitations

CASE-09-E01 is the private candidate; CASE-09-E02 is `case09-review-summary.png` captured in the isolated VM. Receiver authentication results are not independent validation; the planned account/security-alert classification was not supported by observed content.
