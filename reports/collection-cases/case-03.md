# CASE-03 — Casino free-spins promotion

**Status:** Complete — offline static investigation

**Evidence class:** Real-world collection email, recipient-anonymized by its source

**Analyst / analysis date:** ToniGift / 2026-12-31 UTC

**Source:** Phishing Pot pinned revision `9bd4695f987b79e67d72c3b274aa91458b041b52`; private candidate `/home/analyst/lab-private/samples/case-03.eml`; reviewed in the isolated guest.

**Acquired message SHA256:** `7afaf19e99c85e7977df8590441fb09111abf841ee3b1ef8e8072f47b4330eeb`

## Summary

The message advertises 300 free spins and links to a casino-style promotion. The receiver-reported SPF result is fail, the sender uses an unrelated Microsoft-hosted tenant identity, and the message uses urgency/reward language; no compromise or successful victim action was observed.

## Header findings

| Field | Observation |
| --- | --- |
| From / Return-Path / Reply-To | From `Wilsdino casino rewards <morgan[.]williams[@]kiofrozenkings2501[.]onmicrosoft[.]com>`; Return-Path uses the same address; Reply-To not present. |
| Date / subject | `Wed, 08 Jul 2026 20:05:41 +0000`; `Exclusive Offer Inside: 300 Free Spins for New Players at Wilsdino bonus!` |
| SPF | Receiver header reports `fail`; sender IP `209[.]85[.]218[.]50` is not permitted for the envelope domain. |
| DKIM | Receiver header reports pass for `kiofrozenkings2501-onmicrosoft[.]com`; independently unverified. |
| DMARC | Receiver header reports `none`; alignment and trust boundary were not independently established. |

## Indicators

| Type | Defanged value or SHA256 | Role / evidence reference |
| --- | --- | --- |
| message_sha256 | `7afaf19e99c85e7977d8590441fb0911abf841ee3b1ef88e072f47b4330eeb` | CASE-03-E01 integrity identifier |
| domain | `kiofrozenkings2501[.]onmicrosoft[.]com` | Envelope/sender context; CASE-03-E02 |
| domain | `woundsplay[.]com` | Promotional href host; CASE-03-E02 |

## URL / attachment analysis

Offline review exposed multiple defanged `woundsplay[.]com` anchors, including sign-up/play and search-style paths. No URL was opened, redirected, or reputation-checked. No attachment was established from the captured summary; attachment execution and external scanning were not performed.

## Evidence screenshot

![CASE-03 individual offline review capture](../../docs/screenshots/case03-review-full.png)

This full local capture is retained as case evidence and may contain raw header, URL and body details.

## Technique mapping

**T1566.002 — Spearphishing Link**, provisional: the message directs the recipient to promotional links. Credential theft, malware, and victim interaction are not established.

## Verdict and confidence

**Suspicious — high confidence in escalation; medium confidence in malicious intent.** Reward bait, the SPF failure, and the sender context support quarantine and campaign search. A legitimate unsolicited promotion remains a narrower alternative explanation.

## Recommended actions

Quarantine matching messages, search for the sender and `woundsplay[.]com`, and ask recipients whether they clicked or registered. Preserve the original message for response handling. No containment or external checks were performed.

## Evidence and limitations

CASE-03-E01 is the private candidate; CASE-03-E02 is `case03-review-summary.png` captured in the isolated VM. The report contains defanged indicators only; receiver assertions were not independently validated.
