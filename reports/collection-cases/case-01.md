# CASE-01 — Crypto-wallet extension impersonation

**Status:** Complete — static investigation with official-vendor reference check

**Evidence class:** Real-world collection email, recipient-anonymized by its source

**Analyst / analysis date:** ToniGift, with analysis assistance / 2026-12-15 UTC

**Source:** [Phishing Pot, pinned revision](https://github.com/rf-peixoto/phishing_pot/tree/9bd4695f987b79e67d72c3b274aa91458b041b52), `email/sample-10.eml`; acquired inside the guest at `2026-12-15T16:38:34Z`.

**Acquired message SHA256:** `67eef5d507d212f551052d778732ee86ee48a17ecd686b4e0ba78f00493ddf11`

## Summary

The message presents itself as an OKX wallet-extension promotion and asks the recipient to install a browser extension and create or import a wallet. Its actual Chrome Web Store href uses a different extension ID from the listing URL present in the HTML text, making the specific destination suspicious even though the hosting domain is legitimate.

## Header findings

| Field | Observation |
| --- | --- |
| From / Return-Path | Display name `OKX Extension`; address `hpayMonitorPlatform[@]handpay[.]com[.]cn`; envelope address uses the same domain. Reply-To is not present. |
| External hop | A sample Received entry reports `spam1[.]handpay[.]com[.]cn` / `180[.]168[.]61[.]82` connecting to Outlook protection. Earlier private routing details are omitted. |
| SPF | Receiver header reports `none`; Received-SPF also says `None`. Do not convert this to `fail`. |
| DKIM | Reports `fail (no key for signature)`; the signing-domain field contains a URL-like `hxxp://dev[.]roombird[.]ru` value. No independent signature validation was performed. |
| DMARC | Reports `none`; a separate `compauth=pass` does not establish DMARC success. |

The receiving system's trust boundary was not independently established. These are assertions in an anonymized collection copy, not a reconstruction of original transport authentication.

## Indicators and URL analysis

- Sender context: `handpay[.]com[.]cn` is inconsistent with the claimed OKX identity; compromise or unauthorized use is not established.
- Actual href: `hxxps://chromewebstore[.]google[.]com/detail/окх-wаllеt-dashboard/inophibkolocpigmkhllfkdkiccjpggg?hl=fr&authuser=1`.
- The listing slug contains Cyrillic lookalikes. More significantly, the actual extension ID is `inophibkolocpigmkhllfkdkiccjpggg`, whereas the other store URL in the HTML identifies `mcohilncbfahbmgdjkbpemcciiolgcge`.
- On 2026-12-15, an independently located [OKX help page](https://www.okx.com/en-au/help/how-do-i-buy-nfts) identified `mcohilncbfahbmgdjkbpemcciiolgcge` as its wallet extension. That supports the ID comparison; it does not establish what the other extension executes.
- Instructions include creating a wallet or importing an existing one. That creates a potential wallet-exposure concern; actual seed collection or extension behavior was not observed.
- No attachments or MIME defects were reported. The destination was not visited; listing ownership, redirects, reputation and extension contents were not checked. Do not block the entire Chrome Web Store domain on this evidence.

## Evidence screenshot

![Offline defanged URL evidence from the guest](../../docs/screenshots/case01-url-review.png)

E02 screenshot: the anchor href and a separate URL found in HTML text identify different store listings. No listing was opened or extension executed. E03 is the independently obtained official-vendor reference linked above.

## Technique mapping

**T1566.002 — Spearphishing Link**, provisional delivery-pattern mapping: an email directs the recipient to a potentially deceptive extension listing. Installation, execution and credential theft are not established and receive no additional mapping.

## Verdict and confidence

**Suspicious — high confidence in the need for investigation.** Brand/sender inconsistency and a destination ID different from the vendor-referenced extension support escalation. Authorization of an alternate listing and its contents remain unverified; a malicious payload is not confirmed.

## Recommended actions and limitations

Quarantine related messages pending validation of the specific extension ID through an independently obtained vendor source. Search browser inventory for that ID and ask whether installation or wallet import occurred; escalate any exposure through the organization's response process. No containment actions were performed. E01 is the preserved guest-only message and acquisition manifest; E02 is the offline header/body/URL and attachment-metadata review. Recipient details and private routing values are omitted from this public report.
