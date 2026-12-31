# CASE-05 — Casino free-chance promotion

**Status:** Complete — offline static investigation

**Evidence class:** Real-world collection email, recipient-anonymized by its source

**Analyst / analysis date:** ToniGift / 2026-12-31 UTC

**Source:** Phishing Pot pinned revision `9bd4695f987b79e67d72c3b274aa91458b041b52`; private candidate `/home/analyst/lab-private/samples/case-05.eml`; reviewed in the isolated guest.

**Acquired message SHA256:** `9f65b183fc001af8f7115288e86fb6e23f374a5d62f52b0793280c8b3f03ea70`

## Summary

The message advertises a 150-free-chance offer, a 100% bonus up to $750, and 200 free spins. SPF is reported fail, the content is an unsolicited casino lure, and the review captured links but did not establish a PDF or any other attachment.

## Header findings

| Field | Observation |
| --- | --- |
| From / Return-Path / Reply-To | From display name `Deposit Refund Required`; address is in `azsgameterion04[.]onmicrosoft[.]com`; Return-Path `peyton[.]clark[@]azsgameterion04[.]onmicrosoft[.]com`; Reply-To not present. |
| Date / subject | `Tue, 07 Jul 2026 21:24:53 -0700`; `150 free chance!` |
| SPF | Receiver header reports `fail`; sender IP `209[.]85[.]222[.]50` is not permitted for the envelope domain. |
| DKIM | Receiver header reports pass for `azsgameterion04-onmicrosoft[.]com`; independently unverified. |
| DMARC | Receiver header reports `none`; receiver trust boundary was not independently established. |

## Indicators

| Type | Defanged value or SHA256 | Role / evidence reference |
| --- | --- | --- |
| message_sha256 | `9f65b183fc001af8711528e86fb6e23f374a5d62f52b0793280c8b3f03ea70` | CASE-05-E01 integrity identifier |
| domain | `azsgameterion04[.]onmicrosoft[.]com` | Envelope/sender context; CASE-05-E02 |
| domain | `woundsplay[.]com` | Promotional href host; CASE-05-E02 |

## URL / attachment analysis

The offline body/anchor review showed defanged `woundsplay[.]com` promotional links and bonus language. No URL was opened or reputation-checked. The captured summary did not establish a PDF or other MIME attachment; no attachment was executed or externally scanned.

## Evidence screenshot

![CASE-05 individual offline review capture](../../docs/screenshots/case05-review-full.png)

This full local capture is retained as case evidence and may contain raw header, URL and body details.

## Technique mapping

**T1566.002 — Spearphishing Link**, provisional. The delivery pattern is a reward lure with promotional links; malware and credential theft are not established.

## Verdict and confidence

**Suspicious — high confidence in escalation; medium confidence in malicious intent.** The sender context, SPF failure, and reward bait warrant quarantine and campaign search. A legitimate unsolicited casino advertisement is a less concerning alternative but remains possible.

## Recommended actions

Quarantine matching messages, search for the envelope domain and `woundsplay[.]com`, and ask recipients whether they clicked or supplied information. No containment or external checks were performed.

## Evidence and limitations

CASE-05-E01 is the private candidate; CASE-05-E02 is `case05-review-summary.png` captured in the isolated VM. Attachment status remains not established from the preserved summary.
