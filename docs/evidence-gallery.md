# Evidence gallery

[← Portfolio home](../README.md) · [Investigation casebook](casebook.md) · [Lab and tooling](lab-overview.md)

These are genuine, privacy-reviewed captures of observed outputs. Open a capture to inspect its native resolution. The screenshots support the recorded findings; they are not recreated dashboards or independent scanner verdicts.

## PERSONAL-01 — personally received email

The complete [SwissTransfer financial-lure investigation](../reports/received-emails/personal-01.md) links all five native VirtualBox captures and the host audit transcript to their evidence IDs. Unique transfer tokens and private mailbox identifiers are withheld from the public record.

| Evidence stage | What the capture demonstrates | View |
| --- | --- | --- |
| Integrity and offline guest | Matching SHA256; 15,509-byte file; mode `400`; loopback network interface only | [Integrity capture](screenshots/personal-01-integrity.png) |
| Header review | Receiver-reported SPF, DKIM and DMARC passes; Reply-To withheld | [Header capture](screenshots/personal-01-headers.png) |
| Financial lure | Actual decoded claim of USD 36,824.44 and the request to follow a second link; numeric user identifier withheld | [Lure capture](screenshots/personal-01-lure.png) |
| MIME attachment review | Empty attachment list and matching original-message hash | [Attachment capture](screenshots/personal-01-attachments.png) |
| URL review | Ten candidate records across six hostnames; paths and tokens withheld | [Host inventory capture](screenshots/personal-01-urls.png) |
| Host isolation | Ten passing configuration checks; saved as an actual text transcript, not a recreated screenshot | [Audit transcript](personal-01-isolation-audit.txt) |

### Selected capture: financial lure

![Actual privacy-filtered terminal output containing the withdrawal lure](screenshots/personal-01-lure.png)

*The privacy-filtered offline body excerpt preserves the claimed amount and requested action while withholding the numeric user identifier. The remotely offered PDF and downstream link were not opened.*

## CASE-01 — destination mismatch

![CASE-01 offline extraction of defanged URL candidates](screenshots/case01-url-review.png)

The actual browser-extension href identifies a different listing from the vendor-referenced extension described in the message text. An independently located [OKX help page](https://www.okx.com/en-au/help/how-do-i-buy-nfts) identifies the vendor-referenced extension. This demonstrates a destination discrepancy, not extension behavior; neither the conflicting listing nor its code was executed. See the [complete report](../reports/collection-cases/case-01.md).

## CASE-02 — offline header review

![CASE-02 full offline header review](screenshots/case02-review-headers-full.png)

The full local capture shows the offline header review, candidate filename and matching message hash. Sender addresses, routing details, message IDs, URLs and body content remain in this local capture; see the [complete CASE-02 report](../reports/collection-cases/case-02.md) for the sanitized findings and limitations.

## CASE-07 — offline header review

![CASE-07 full offline header review](screenshots/case07-review-headers-full.png)

The full local capture shows the offline header review, candidate filename and matching message hash. Sender addresses, routing details, message IDs, URLs and body content remain in this local capture; see the [complete CASE-07 report](../reports/collection-cases/case-07.md) for the sanitized findings and limitations.

## CASE-10 — offline summary review

![CASE-10 full offline summary review](screenshots/case10-review-summary-full.png)

The full local capture shows the offline summary review, candidate filename and matching message hash. Sender addresses, routing details, message IDs, URLs and body content remain in this local capture; see the [complete CASE-10 report](../reports/collection-cases/case-10.md) for the sanitized findings and limitations.

## Offline validation

![Captured synthetic regression and CLI verification in the isolated guest](screenshots/offline-tests.png)

The original guest-validation capture shows the synthetic regression and CLI checks after restoring the clean snapshot. These are software-validation results, not real-case verdicts. The [validation record](validation.md) describes the test scope, and [the harmless example report](../examples/demo-report.md) demonstrates the reporting format.

## Privacy and evidentiary limits

The actual email exports, credentials, sensitive transfer links, private mailbox information, and guest disk images are not distributed. Public captures may show a deliberately filtered view of authentic terminal output; such views are explicitly identified. Defanging replaces link syntax but does not anonymize identifiers, so sensitive values are separately withheld. See the [publication checklist](publishing.md).
