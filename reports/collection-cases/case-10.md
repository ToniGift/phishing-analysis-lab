# CASE-10 — Casino golden-balls promotion

**Status:** Complete — offline static investigation

**Evidence class:** Real-world collection email, recipient-anonymized by its source

**Analyst / analysis date:** ToniGift / 2026-12-31 UTC

**Source:** Phishing Pot pinned revision `9bd4695f987b79e67d72c3b274aa91458b041b52`; private candidate `/home/analyst/lab-private/samples/case-10.eml`; reviewed in the isolated guest.

**Acquired message SHA256:** `2f578d9624d7e89a9b0898727ac375ba158d30f4ecaac85d43c7fde41eb771c8`

## Summary

The message advertises “25 Golden Balls” and uses reward-oriented promotional copy with links to `woundsplay[.]com`. The receiver-reported SPF result is fail and the sender uses an unrelated Microsoft-hosted tenant identity; no successful victim action, malware, or attachment was established.

## Header findings

| Field | Observation |
| --- | --- |
| From / Return-Path / Reply-To | From `Mega money 1 million <taylor[.]carter[@]gbnfrostbornwarriors02[.]onmicrosoft[.]com>`; Return-Path uses `taylor[.]carter[@]gbnfrostbornwarriors02[.]onmicrosoft[.]com`; Reply-To not present. |
| Date / subject | `Mon, 06 Jul 2026 11:29:28 -0700`; `25 Golden Balls` |
| SPF | Receiver header reports `fail`; sender IP `209[.]85[.]218[.]53` is not permitted for the envelope domain. |
| DKIM | Receiver header reports pass for `gbnfrostbornwarriors02-onmicrosoft[.]com`; independently unverified. |
| DMARC | Receiver header reports `none`; receiver trust boundary was not independently established. |

## Indicators

| Type | Defanged value or SHA256 | Role / evidence reference |
| --- | --- | --- |
| message_sha256 | `2f578d9624d7e89a9b0898727ac375ba158d30f4ecaac85d43c7fde41eb771c8` | CASE-10-E01 integrity identifier |
| domain | `gbnfrostbornwarriors02[.]onmicrosoft[.]com` | Envelope/sender context; CASE-10-E02 |
| domain | `woundsplay[.]com` | Promotional href host; CASE-10-E02 |

## URL / attachment analysis

The offline body/anchor review showed defanged `woundsplay[.]com` promotional links, including a play-now style call to action. No URL was opened, redirected, or reputation-checked. No MIME attachment was established in the captured summary; no content was executed or externally scanned.

## Evidence screenshot

![CASE-10 offline review showing the candidate filename and message SHA256](../../docs/screenshots/case10-review-summary-full.png)

This is the full local review capture. It contains raw header and routing details for local evidence review; the sanitized report text above remains the publication summary.

## Technique mapping

**T1566.002 — Spearphishing Link**, provisional: the message directs the recipient to reward-oriented promotional links. Credential theft, malware, and victim interaction are not established.

## Verdict and confidence

**Suspicious — high confidence in escalation; medium confidence in malicious intent.** Reward bait, sender context, and SPF failure support quarantine and campaign search. Legitimate unsolicited advertising remains a possible alternative explanation.

## Recommended actions

Quarantine matching messages, search for the envelope domain and `woundsplay[.]com`, and ask recipients whether they clicked or supplied information. Preserve the original message for response handling. No containment or external checks were performed.

## Evidence and limitations

CASE-10-E01 is the private candidate; CASE-10-E02 is `case10-review-summary.png` captured in the isolated VM. The planned payroll/HR classification was not supported by observed content; receiver authentication results were not independently validated.
