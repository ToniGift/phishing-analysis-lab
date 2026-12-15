# Offline extractor

Requires Python 3.10+; no third-party packages, network access, or API keys. For real samples, run only inside the isolated guest.

```bash
python3 tools/triage_eml.py /path/inside/guest/case-01.eml --output /private/guest/path/case-01.json
```

Without `--output`, JSON goes to stdout. Output files are created exclusively; existing files are never overwritten. Parent directories must already exist. Input is limited to 25 MiB and processing to 1000 MIME parts. These limits are basic guardrails rather than a complete resource sandbox for hostile parsers.

The tool retains duplicate Received and Authentication-Results headers in original order, hashes original message bytes, decodes MIME transfer encodings, gathers HTTP(S) candidates from text and HTML attributes, and hashes decoded attachment bytes. It neither writes attachments nor recursively inspects attached messages. For embedded messages with no accessible decoded byte payload, the hash remains null rather than hashing a reserialization. A malformed MIME message can cause incomplete results; review reported defects and compare with the original.

`declared_content_type` comes from MIME headers and does not establish true file type. `authentication` means header presence and an explicit verification limitation, not an SPF/DKIM/DMARC verdict. URL `host` values are hostnames, not a public-suffix-aware list of registered domains. An HTML attribute's reference may be relative, a non-HTTP scheme, or an identifier; it is retained as evidence without navigating it.

The extractor does not associate anchor display text with each href automatically, identify sender lookalikes, perform robust IOC validation, decode QR images, analyze macros, inspect file magic, or evaluate reputation. Review text URL punctuation against the original. Defanging can also alter dotted strings that are not IOCs. JSON still contains sensitive metadata and needs manual privacy review before any publication.

`review_eml.py` adds private terminal review pages for headers, decoded body text, HTML anchor text versus href, URL candidates and attachment metadata. It refuses real evidence outside the Linux VirtualBox guest or when any non-loopback network adapter exists. Only the exact synthetic fixture path is allowed on the host. Output is defanged but still private: it does not automatically anonymize names or tokens. Scripts and styles are omitted from the text view; HTML and attachments are never rendered or executed.

```bash
python3 tools/review_eml.py ~/lab-private/samples/case-01.eml --page summary
python3 tools/review_eml.py ~/lab-private/samples/case-01.eml --page urls
```

Use the tests for synthetic regression checks:

```bash
python3 -m unittest discover -s tests -v
```
