# Collection-case review runbook

This runbook records the repeatable workflow used for CASE-03, CASE-05, CASE-06 and CASE-09. It is an offline static-analysis procedure. It does not open links, execute attachments, or perform external reputation checks.

## 1. Prepare and isolate the VM

Run these commands on the Windows host from an elevated PowerShell session. Confirm the VM name and snapshot name before changing anything.

```powershell
$vm = "Phishing-Analysis-Lab"
$vbox = "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe"

& $vbox list vms
& $vbox snapshot $vm list
& $vbox snapshot $vm restore "password-verified-fixed"

& $vbox modifyvm $vm --nic1 none
& $vbox modifyvm $vm --clipboard disabled --draganddrop disabled
& $vbox modifyvm $vm --usb off
```

Start the VM and verify that no network adapter, shared folder, clipboard, drag-and-drop, USB, or transfer media is enabled. Do not delete snapshots.

## 2. Verify the candidate area

Inside the guest, run:

```bash
cd /home/analyst/phishing-analysis-lab
ls -la tools
find /home/analyst/lab-private/samples -maxdepth 1 -type f -name 'case-*.eml' -print | sort
```

The four candidates reviewed here are `case-03.eml`, `case-05.eml`, `case-06.eml`, and `case-09.eml` in `/home/analyst/lab-private/samples/`.

## Previously completed investigations

The same isolated workflow was already used for these collection cases. Their reports contain the recorded source path, SHA256, findings, limitations, and evidence references:

| Case | Report | Review status |
| --- | --- | --- |
| CASE-01 | [Crypto-wallet extension impersonation](../reports/collection-cases/case-01.md) | Complete |
| CASE-02 | [Casino deposit promotion](../reports/collection-cases/case-02.md) | Complete |
| CASE-03 | [Casino free-spins promotion](../reports/collection-cases/case-03.md) | Complete |
| CASE-04 | [Gift-card lure](../reports/collection-cases/case-04.md) | Complete |
| CASE-05 | [Casino free-chance promotion](../reports/collection-cases/case-05.md) | Complete |
| CASE-06 | [Casino promo-code lure](../reports/collection-cases/case-06.md) | Complete |
| CASE-07 | [Security-renewal callback](../reports/collection-cases/case-07.md) | Complete |
| CASE-08 | [Diplomatic-agent pretext](../reports/collection-cases/case-08.md) | Complete |
| CASE-09 | [Casino free-spins promotion](../reports/collection-cases/case-09.md) | Complete |
| CASE-10 | [Casino golden-balls promotion](../reports/collection-cases/case-10.md) | Complete |
| CASE-11 | [Visa-themed prize registration](../reports/collection-cases/case-11.md) | Complete |
| CASE-12 | [Parcel customs-fee lure](../reports/collection-cases/case-12.md) | Complete |
| PERSONAL-01 | [Personally received financial lure](../reports/received-emails/personal-01.md) | Complete, separate provenance |

To repeat the collection-case review command for the seven earlier cases:

```bash
for case in 01 02 04 07 08 11 12; do
  python3 tools/review_eml.py "/home/analyst/lab-private/samples/case-${case}.eml" --page summary
done
```

PERSONAL-01 is not a Phishing Pot collection sample. Its documented commands use the separately acquired path:

```bash
python3 tools/review_eml.py /home/analyst/lab-private/samples/personal-01.eml --page summary
python3 tools/review_eml.py /home/analyst/lab-private/samples/personal-01.eml --page urls
python3 tools/review_eml.py /home/analyst/lab-private/samples/personal-01.eml --page attachments
```

## 3. Run the offline review

```bash
python3 tools/review_eml.py /home/analyst/lab-private/samples/case-03.eml --page summary
python3 tools/review_eml.py /home/analyst/lab-private/samples/case-05.eml --page summary
python3 tools/review_eml.py /home/analyst/lab-private/samples/case-06.eml --page summary
python3 tools/review_eml.py /home/analyst/lab-private/samples/case-09.eml --page summary
```

Record the displayed From, Return-Path, Reply-To, subject, date, receiver-reported SPF/DKIM/DMARC results, body indicators, URL hosts, attachment observations, and limitations. Missing headers are `not present`, not authentication failures.

## 4. Verify the message hashes

```bash
sha256sum /home/analyst/lab-private/samples/case-03.eml
sha256sum /home/analyst/lab-private/samples/case-05.eml
sha256sum /home/analyst/lab-private/samples/case-06.eml
sha256sum /home/analyst/lab-private/samples/case-09.eml
```

The captured hashes are:

| Case | SHA256 |
| --- | --- |
| CASE-03 | `7afaf19e99c85e7977df8590441fb09111abf841ee3b1ef8e8072f47b4330eeb` |
| CASE-05 | `9f65b183fc001af8f7115288e86fb6e23f374a5d62f52b0793280c8b3f03ea70` |
| CASE-06 | `f539196ed30c62ade31e55f92849be2cb747e3e12d44da3c7e2746d963bee238` |
| CASE-09 | `1a61bb308f4c4a23e86f59e5c1c6a8d9271a65a59706ddabf676e727d28fe6fe` |

## 5. Capture and cross-check evidence

Capture one private VM screenshot per completed collection case showing the review command, candidate filename, and matching SHA256. The current local VM captures are:

```text
C:\Users\ToniGift\VirtualBox VMs\Phishing-Analysis-Lab\case02-review-headers.png
C:\Users\ToniGift\VirtualBox VMs\Phishing-Analysis-Lab\case03-review-summary.png
C:\Users\ToniGift\VirtualBox VMs\Phishing-Analysis-Lab\case04-review-headers.png
C:\Users\ToniGift\VirtualBox VMs\Phishing-Analysis-Lab\case05-review-summary.png
C:\Users\ToniGift\VirtualBox VMs\Phishing-Analysis-Lab\case06-review-summary.png
C:\Users\ToniGift\VirtualBox VMs\Phishing-Analysis-Lab\case07-review-headers.png
C:\Users\ToniGift\VirtualBox VMs\Phishing-Analysis-Lab\case08-review-headers.png
C:\Users\ToniGift\VirtualBox VMs\Phishing-Analysis-Lab\case09-review-summary.png
C:\Users\ToniGift\VirtualBox VMs\Phishing-Analysis-Lab\case10-review-summary.png
C:\Users\ToniGift\VirtualBox VMs\Phishing-Analysis-Lab\case11-review-headers.png
C:\Users\ToniGift\VirtualBox VMs\Phishing-Analysis-Lab\case12-review-headers.png
```

CASE-01 has the privacy-reviewed repository capture `docs/screenshots/case01-url-review.png`. CASE-02, CASE-07 and CASE-10 also have privacy-filtered gallery captures under `docs/screenshots/case02-integrity.png`, `docs/screenshots/case07-integrity.png`, and `docs/screenshots/case10-integrity.png`. PERSONAL-01 has its separate privacy-reviewed captures under `docs/screenshots/personal-01-*.png`.

Cross-check every screenshot against the command output and candidate path before writing the report. Do not copy raw emails, recipient data, or private screenshots into the public repository without privacy review.

## 6. Write and validate reports

```powershell
python tools/check_lab.py
git diff --check
git status --short
```

`check_lab.py` validates report hashes, IOC/report consistency, unit tests, and synthetic CLI scenarios. It does not certify real-case conclusions or privacy.

## 7. Commit gate

Show the four report summaries and screenshot filenames for human review before committing. Commit and push only after explicit confirmation, using the configured Git identity. Do not add Codex as an author.
