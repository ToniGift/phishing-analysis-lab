# Test drive

## On the Windows host — harmless synthetic data only

Open PowerShell in this checkout and run:

```powershell
python tools/check_lab.py
python tools/triage_eml.py examples/synthetic-message.txt
```

The first command validates local content, runs fifteen regression tests, then exercises the CLI with twelve generated synthetic messages. The second prints the demo's extracted headers, defanged URL candidates, MIME references, hash and limitations. It does not make a phishing verdict or contact a website.

Compare the output with [the demonstration report](../examples/demo-report.md). Notice that the actual href uses `login[.]example`, the displayed text uses `portal[.]example`, and a separate image points to `pixel[.]example`. The authentication headers are fictional assertions, not independently authenticated results.

## In the Ubuntu lab

After provisioning and the isolation audit are complete, launch the VM:

```powershell
python tools/check_vm.py
& .\infra\Start-Lab.ps1
```

Use the local guest credentials from `C:\Users\ToniGift\VirtualBox VMs\Phishing-Analysis-Lab\LOCAL-VM-ACCESS.txt`; do not commit or paste that file. Open a terminal in the guest:

```bash
cd ~/phishing-analysis-lab
python3 tools/check_lab.py
python3 tools/triage_eml.py examples/synthetic-message.txt
```

Tools live in `/opt/phishing-lab-tools/bin`, `/opt/pdf-tools`, and `/opt/cyberchef`. The Xfce desktop includes a text editor, terminal, and Epiphany browser for local CyberChef. Use the browser only with networking disabled when processing evidence.

Guest tool checks:

```bash
file --version
exiftool -ver
/opt/phishing-lab-tools/bin/olevba --help
python3 /opt/pdf-tools/pdfid.py --help
python3 /opt/pdf-tools/pdf-parser.py --help
```

No live samples are preinstalled. Proceed to [the first real case](first-case.md) after you can explain the synthetic result. The host audit must pass before real evidence: no connected network, shared folders, clipboard, drag-and-drop, USB, mounted transfer ISO or serial logging. Re-run it whenever VM settings change.
