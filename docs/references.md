# References

Documentation checked on 2026-12-14. These are legitimate reference links; message-derived indicators must be defanged.

- [Phishing Pot](https://github.com/rf-peixoto/phishing_pot): primary candidate collection; read its warnings and license in the VM before selecting samples.
- [Malware Traffic Analysis](https://www.malware-traffic-analysis.net/): alternate source; some posts contain dangerous downloads. Acquire only in the VM.
- [MITRE ATT&CK: Phishing](https://attack.mitre.org/techniques/T1566/), [attachment](https://attack.mitre.org/techniques/T1566/001/), and [link](https://attack.mitre.org/techniques/T1566/002/): use evidence-supported mappings.
- [VirusTotal: how it works](https://docs.virustotal.com/docs/how-it-works): submissions are shared with examining partners; prefer hash lookups and avoid sensitive uploads.
- [urlscan API best practices](https://docs.urlscan.io/pages/api-best-practices): search existing scans first and consider personal information in URLs. This lab does not submit scans automatically.
- [oletools installation](https://github.com/decalage2/oletools/wiki/Install): upstream install guidance.
- [Didier Stevens PDF tools](https://blog.didierstevens.com/programs/pdf-tools/): official PDFiD and pdf-parser downloads, checksums, and usage. PDFiD scans keywords; pdf-parser inspects objects without rendering.
- [CyberChef](https://github.com/gchq/CyberChef): acquire an offline release for decoding.
- [ExifTool](https://exiftool.org/), [MXToolbox](https://mxtoolbox.com/), and [AbuseIPDB](https://www.abuseipdb.com/): supporting tools; reputation and present-day DNS are contextual evidence.

Record the exact version, source revision, and lookup timestamps used in each investigation; these links alone are not case evidence.
