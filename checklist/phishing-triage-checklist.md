# Phishing triage checklist

Case ID: ______  Analyst: ______  Analysis time (UTC): ______

## Preserve and scope

- [ ] Use the isolated VM. Confirm snapshot, disabled shared folders/clipboard, and disconnected adapter before opening evidence with a text parser.
- [ ] Preserve the original bytes read-only outside the repo. Record source, acquisition time, source revision/path, message SHA256, and any redactions made to published excerpts.
- [ ] Establish whether a user clicked, entered credentials, approved MFA, downloaded/opened a file, or sent payment. For a lab, mark this unknown unless evidence states otherwise.
- [ ] Maintain a private evidence log. Never replace missing evidence with an assumption.

## Headers and sender

- [ ] Compare display name, From, Return-Path, Reply-To, and Message-ID domain. Record anomalies; differences can be legitimate.
- [ ] Read Received entries chronologically from the bottom, but trust only the chain anchored to a known receiving system. Identify its observed external connecting hop; earlier attacker-supplied hops may be fabricated.
- [ ] Record raw Authentication-Results excerpts and authserv-id. Identify which receiver is trusted. If this cannot be established, say so.
- [ ] Record SPF result and envelope domain, DKIM result and signing `d=` domain, DMARC result and alignment with visible From. Use `not present` for an absent result, distinct from an explicit `none` or `fail`.
- [ ] Separate receiver-reported results from independently verified results. This tool performs no DNS or cryptographic checks. Forwarding can break SPF; mailing-list changes can break DKIM.
- [ ] Review lookalikes, Unicode/punycode, free-mail sender context, registration history, and organizational context. Domain age alone does not determine maliciousness. Current DNS cannot establish historic authentication.

## Body and links

- [ ] Review decoded plain text and HTML as text. Record urgency, authority, payment changes, credential requests, suspicious QR codes, and unusual reply instructions.
- [ ] Compare displayed link text with actual hrefs. Note forms, tracking images, and CSS/JavaScript constructs that a basic extractor may miss.
- [ ] Defang URLs, domains, email addresses, and IPs. Redact personal query strings and tokens separately, preserving an explicit redaction note.
- [ ] Search existing URL/domain reputation reports before requesting new scans. Record provider, lookup time, report date, report reference, detections, and uncertainty. No hit is not a clean verdict.
- [ ] Inspect existing redirect chains and landing-page screenshots. Do not expand a shortener by clicking or fetching it locally. A new third-party scan can contact the attacker and expose a token.
- [ ] Decode QR content offline without navigating. Record a defanged result and confidence; an image by itself does not prove a QR phishing destination.

## Attachments

- [ ] Record original filename (redact if sensitive), MIME-declared type, decoded size, SHA256, and MIME part number. Hash decoded attachment bytes rather than the base64 text.
- [ ] In the VM only, compare magic bytes (`file`) with filename and MIME type. Inspect metadata with ExifTool. The Python tool reports declared types, not file-magic identification.
- [ ] Search VirusTotal by SHA256 first. An unknown hash is unknown, not safe. Do not upload private files or full emails.
- [ ] For Office files, inspect macros statically with oletools. For PDFs, inspect PDFiD keywords and pdf-parser objects. Record outputs; suspicious keywords do not prove execution.
- [ ] Do not render attachments, enable macros, unpack archives automatically, run scripts, or open embedded messages. Record encrypted, corrupt, or unsupported content as an analysis limitation.

## Decide and hand off

- [ ] Verdict: malicious / suspicious / benign. Confidence: low / medium / high, tied to specific evidence and remaining gaps. Pending work stays `not assessed`.
- [ ] Map only supported MITRE ATT&CK techniques: link delivery T1566.002, attachment delivery T1566.001; use parent T1566 or no mapping when specificity is unsupported. Do not force a link/attachment mapping onto a payment-only BEC.
- [ ] Recommend searching for related messages/IOCs, quarantine or purge under the organization's process, and proportionate blocking. Avoid blocking a shared provider or CDN on a single weak indicator.
- [ ] If credentials were submitted: reset through the approved identity process, revoke sessions/tokens, review MFA and sign-in activity, and escalate. If a file ran: isolate the endpoint and escalate to response staff.
- [ ] For payment fraud, contact finance using a known channel and begin the organization's fraud process. Do not reply to attacker-provided contact details.
- [ ] State actions as recommendations unless they were actually performed and verified.
- [ ] Sanitize public evidence, update the IOC CSV and README, and complete the publication checklist.
