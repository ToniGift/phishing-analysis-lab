# First real investigation

Do not run real-sample commands on the host. Finish [VM setup](vm-setup.md) first.

1. Put a copy of this repository inside the guest using a clean source transfer before handling evidence. Run the synthetic tests there.
2. In the guest only, inspect the [Phishing Pot repository](https://github.com/rf-peixoto/phishing_pot), its license, and file listing. Select one manageable `.eml` rather than acquiring the whole collection. Record the exact source commit, path, retrieval timestamp and context. A collection label is not sufficient evidence for your verdict.
3. Save the original as `~/lab-private/samples/case-01.eml`, then disconnect the guest network. Preserve the bytes:

   ```bash
   chmod 400 ~/lab-private/samples/case-01.eml
   sha256sum ~/lab-private/samples/case-01.eml
   python3 tools/triage_eml.py ~/lab-private/samples/case-01.eml --output ~/lab-private/results/case-01.json
   ```

4. Inspect the JSON as text. It contains defanged evidence, but may still contain private data. Do not publish it. The parser does not fetch links, render HTML, write attachments, decode QR images, follow redirects, or make reputation requests. It is not a complete phishing detector.
5. Complete the checklist. Compare all relevant headers against the original. If the receiver trust boundary is unknown, label authentication as unverified. Missing results are valid limitations.
6. Search existing VirusTotal reports by attachment SHA256 and existing urlscan reports by relevant indicators in a clean browser. Record lookup time and report date separately. Do not click message-derived links, rescan, or submit private evidence. If access is unavailable, state `not performed` and continue with a qualified verdict.
7. If attachment inspection is necessary, use a dedicated VM-only extraction method, preserve hashes, and work offline. The included parser intentionally does not write attachments. Do not execute, render, or automatically unpack them.
8. Replace `reports/collection-cases/case-01.md` using the report template. Keep source provenance, evidence IDs, and limitations; redact personal data. Add only relevant real IOCs to the CSV, mark the README case status accurately, and update the completed count.
9. Run the publication checklist before exporting sanitized text. Do not copy raw guest evidence to the host. Use the same process for the other 11 cases; revise planned coverage based on actual evidence.

**Completion gate:** a real source and original hash, defensible header review, documented URL/attachment work or limitations, defanged indicators, supported verdict/confidence, and actionable handoff. A blank form or synthetic exercise does not count.
