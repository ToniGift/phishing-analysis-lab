# CASE-02 — Casino deposit promotion with opaque links

**Status:** Complete — static investigation; phishing not confirmed

**Evidence class:** Real-world collection email, recipient-anonymized by its source

**Analyst / analysis date:** ToniGift, with analysis assistance / 2026-12-15 UTC

**Source:** [Phishing Pot, pinned revision](https://github.com/rf-peixoto/phishing_pot/tree/9bd4695f987b79e67d72c3b274aa91458b041b52), `email/sample-12.eml`; acquired inside the guest on 2026-12-15 UTC. Exact acquisition time is retained in the private manifest.

**Acquired message SHA256:** `df43448c2c42e1a441f2899e2f21c0d5b0d61717dd2a66a1136326961e3caec1`

## Summary

The message advertises a Union Jackpots deposit bonus using the code `UNJ1` and multiple opaque links on `wizardstriker[.]com`. It is consistent with unsolicited gambling promotion; the inspected evidence does not establish credential theft, malware delivery, or a fraudulent gambling destination.

## Header findings

| Field | Observation |
| --- | --- |
| Sender identities | Display name `Online Casino Promotions`; From and Return-Path use the same Microsoft tenant domain. Personal local-part and tenant identifier are withheld. Reply-To is not present. |
| SPF | Reports `fail` for the envelope domain, with connecting IP `209[.]85[.]222[.]51` and a Google mail hostname. Forwarding or third-party sending could explain this result. |
| DKIM | Reports `pass` for a `gappssmtp[.]com` signing domain; this does not authenticate the visible casino brand. |
| DMARC | Reports `none`, not pass or fail. |
| Trust limit | Original receiver trust and signature validity were not independently verified. The reported connecting IP has not been independently established as the original sender. |

## Indicators and content analysis

- Relevant link host: `wizardstriker[.]com`; paths are long opaque tracking strings, withheld from the public report. Example representation: `hxxps://wizardstriker[.]com/[redacted-tracking-path]`.
- Anchor labels include `Get Bonus`, `Claim Your Throne Now`, `LIVE DEALER`, and `All Promotions`. The final landing domains and redirect chains are unknown.
- The decoded text view contains about 431,000 characters, largely noise-like material before the promotional copy. This may impede manual triage; its purpose and encoding were not established.
- Visible copy requests a deposit, advertises a 400% bonus and free spins, and supplies terms. These are promotional claims, not independently verified offers.
- No attachments or MIME defects were reported. Existing reputation reports, registration information and landing pages were not checked. No URL was opened or submitted for scanning.

## Evidence screenshot

![CASE-02 individual offline review capture](../../docs/screenshots/case02-review-full.png)

This full local capture is retained as case evidence and may contain raw header and routing details.

## Technique mapping

**No confirmed ATT&CK mapping.** Promotional links alone do not establish an adversary phishing technique. T1566.002 would be appropriate only if further evidence established deceptive link delivery for adversarial access.

## Verdict and confidence

**Suspicious / likely unsolicited promotion — medium confidence; phishing unconfirmed.** The sender/brand context, opaque destinations and noise-like content warrant caution. Legitimate affiliate marketing or spam is a plausible alternative; an SPF failure or collection label alone is insufficient to call the message malicious.

## Recommended actions and limitations

Handle under the organization's unwanted-mail policy and search existing link reputation if escalation is needed. Do not block Google infrastructure, `onmicrosoft[.]com` or `gappssmtp[.]com` wholesale. Confirm any user interaction before proposing account containment. No response actions were performed. E01 is the preserved guest-only message/manifest; E02 is the offline sender/authentication, decoded text, anchor and attachment review. Personal sender details, tenant identifiers and tracking paths are omitted publicly.
