# DEMO-01 — Synthetic account-verification lure

**Status:** Complete synthetic exercise; excluded from the 12 real cases

**Analyst:** ToniGift (prepared with coding assistance)

**Analysis date (UTC):** 2026-12-14

**Source:** Locally authored harmless [synthetic-message.txt](synthetic-message.txt)

**Message SHA256:** `8ec465a6e7df83f3dc4dfc3adfa36875e9a826fef76dc460d56b07f923bef954`

## Summary

This fictional message impersonates IT support and pressures a recipient to verify an account immediately. Its HTML anchor displays a different domain from its actual destination, illustrating a credential-themed phishing lure without hosting a real landing page.

## Header findings

| Field | Observation | Limitation |
| --- | --- | --- |
| From | `support[@]notice[.]example` | Fictional sender |
| Return-Path | `bounce[@]mailer[.]example` | Different envelope domain is contextual, not conclusive |
| Reply-To | `help[@]reply[.]example` | Different reply domain |
| Received | `192[.]0[.]2[.]10` to `receiver[.]example` | Fabricated training hop; no established trust boundary |
| SPF | Header reports `fail` for `mailer[.]example` | Synthetic assertion, not verified |
| DKIM | Header reports `none`; no DKIM signature present | Synthetic assertion |
| DMARC | Header reports `fail` for `notice[.]example` | Synthetic assertion, not independently validated |

## Indicators (synthetic only)

| Type | Defanged value | Role |
| --- | --- | --- |
| URL | `hxxps://login[.]example/verify?campaign=demo` | Actual anchor destination and plain-text link |
| URL | `hxxps://portal[.]example/` | Displayed anchor text; not the href |
| URL | `hxxps://pixel[.]example/open?id=demo` | Image source, consistent with an open-tracking pattern |

These are reserved example names and a documentation IP, not operational IOCs. They are intentionally excluded from the real-case IOC CSV.

## Analysis and evidence

E01: original synthetic fixture. E02: [offline parser output](demo-output.json). E03: manual inspection of the fixture as text, without rendering HTML.

The parser identified three distinct HTTP(S) URL candidates, an anchor href, and an image src. Manual comparison confirms that displayed `portal[.]example` differs from href `login[.]example`. The 1-by-1 image suggests tracking behavior; no request was made, so collection is not proven. There are no attachments. Domain registration, DNS, external scans, redirect checks, and landing-page inspection were not performed. No screenshots were produced; text evidence is sufficient for this static demonstration.

## Technique mapping

[T1566.002 — Spearphishing Link](https://attack.mitre.org/techniques/T1566/002/) is used as an illustrative delivery mapping because the exercise asks the recipient to follow a deceptive link. It is not evidence of an actual adversary campaign, successful credential capture, or targeted victim selection.

## Verdict and confidence

**Exercise verdict:** Suspicious, high confidence in the observable lure pattern. The urgency, verification request, and displayed-link mismatch warrant investigation. A legitimate mail system can use different domains, and authentication failures alone would not prove malice; there is no real destination or compromise evidence in this fixture.

## Recommended actions

In a real case, inspect existing URL reputation and establish header trust, search for related messages, confirm user exposure, and escalate if credentials were entered. For this demonstration, take no operational blocking or incident response action. None was performed.
