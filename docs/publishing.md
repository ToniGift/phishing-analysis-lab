# Publishing the portfolio

The target repository is [ToniGift/phishing-analysis-lab](https://github.com/ToniGift/phishing-analysis-lab). The account and empty repository were verified before the first publication. Never place raw evidence in a commit, including a private one. The commands below document how to publish a copy; they are not a record of what has been executed.

## Review the exact files

- [ ] Report counts and statuses match the case register; synthetic demonstrations are labeled separately.
- [ ] No raw `.eml`, attachments, archives, mailbox exports, packet captures, secrets, or private logs are staged. `.gitignore` is a convenience, not a security boundary; it cannot protect an already tracked file.
- [ ] All real-message-derived domains, URLs, emails and IPs are defanged. Legitimate documentation links may remain live. The explicitly synthetic fixture deliberately contains reserved example addresses so the extractor can be tested; do not use that exception for real samples.
- [ ] Names, personal mail addresses, tenant IDs, internal hosts, tokens, QR contents, screenshots, and sensitive query parameters are reviewed and redacted. Hashes can also identify private artifacts; consider context before publishing them.
- [ ] External results contain provider/reference, timestamp, and actual observation. No fabricated detections or screenshots.
- [ ] Only specific, justified ATT&CK mappings and response recommendations are included.
- [ ] Source licensing and privacy permit the published excerpts.

Run from the checkout:

```bash
python tools/check_lab.py
git status --short
git diff --check
```

This directory is already a Git repository. Review and stage explicit portfolio paths rather than unrelated workspace content:

```bash
git add README.md LICENSE .gitignore .gitattributes .github checklist docs examples infra iocs reports templates tests tools
git diff --cached --stat
git diff --cached
```

Create an empty GitHub repository named `phishing-analysis-lab` under your verified account, then use its exact remote URL. If working in a different directory without a repository, initialize Git there first. Review everything before committing/pushing:

```bash
git commit -m "Build phishing analysis lab foundation"
git branch -M main
git remote add origin https://github.com/ToniGift/phishing-analysis-lab.git
git push -u origin main
```

The remote command assumes that repository has been created under the correct account and that no `origin` already exists. Inspect `git remote -v` first. Do not claim the link is published until the remote page has been verified. See [CV wording](cv-entry.md) for what can be claimed now.
