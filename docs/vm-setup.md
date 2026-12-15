# Isolated Ubuntu analysis VM

**Local status: provisioned and tested.** VM `Phishing-Analysis-Lab` uses Ubuntu 24.04 LTS, one vCPU, 3 GB RAM, and a 32 GB dynamically allocated disk. The guest passed fifteen regression tests, twelve synthetic CLI scenarios, and tool command checks. Its powered-off `clean-tools-installed` snapshot was saved and restored, and the host isolation audit passed. See [the test drive](test-drive.md) to use it and [provisioning notes](../infra/README.md) for the image checksum and CPU compatibility adjustment.

The VM lives outside OneDrive in the user's local VirtualBox machine folder. No samples are preinstalled. The instructions below also explain how to reproduce a clean setup on another machine; keep raw evidence out of synchronized host folders.

## Create and isolate

1. Install VirtualBox from its official site and create an Ubuntu VM from an official Ubuntu ISO. A practical starting allocation is 2 CPU cores, 4 GB RAM, and a 30 GB virtual disk if your host has capacity.
2. Use a standard guest account. Disable shared clipboard, drag-and-drop, shared folders, USB passthrough, and unnecessary guest integration. Do not expose host drives to the guest.
3. During software installation only, use NAT with no port forwarding; do not use bridged mode. NAT permits outbound traffic and is not malware containment.
4. Install tools below while the guest is clean. Take a powered-off snapshot named `clean-tools-installed`.
5. Disconnect the guest network adapter for static analysis. Use a separate clean browser environment for legitimate reputation-provider lookups; avoid moving raw samples or sensitive URLs into it.
6. If acquisition is required, temporarily enable NAT in the guest, acquire only the selected evidence, then disconnect immediately. Never browse a sample's destination. Record the acquisition and take a separate investigation snapshot if needed.

Virtualization reduces exposure but is not an absolute boundary. This lab performs static analysis only; detonation and execution are out of scope.

## Install tools in the clean Ubuntu guest

Run these commands **inside Ubuntu**, not PowerShell:

```bash
sudo apt update
sudo apt install --yes python3 python3-venv python3-pip git file libimage-exiftool-perl nano
python3 -m venv ~/venvs/phishing-lab
source ~/venvs/phishing-lab/bin/activate
python -m pip install --upgrade pip
python -m pip install oletools
```

The repository's extraction tool uses only Python's standard library. The separate venv is for analysis tools; record installed versions with `python -m pip freeze` in your private evidence log.

From [Didier Stevens' official PDF tools page](https://blog.didierstevens.com/programs/pdf-tools/), obtain PDFiD and pdf-parser in the guest. Compare SHA256 checksums against the corresponding official release values. Store them in `~/tools/pdf-tools/` and inspect their help output; do not assume Kali package names are available in Ubuntu.

Obtain an offline CyberChef release from the [official repository](https://github.com/gchq/CyberChef). Use it only with the VM network disconnected. A text editor is enough for `.eml`; if you install Thunderbird later, disable remote content and do not render untrusted mail for this static workflow.

## Verify before samples

```bash
python --version
file --version
exiftool -ver
olevba --help
python ~/tools/pdf-tools/pdfid.py --help
python ~/tools/pdf-tools/pdf-parser.py --help
```

Create private evidence storage **inside the guest**, outside the checkout:

```bash
umask 077
mkdir -p ~/lab-private/samples ~/lab-private/results
```

- [ ] Clean snapshot exists; restore has been checked.
- [ ] Shared folders, clipboard, drag-and-drop and USB passthrough disabled.
- [ ] Guest network disconnected before static parsing.
- [ ] Real samples never enter this host workspace, OneDrive, or the Git repository.
- [ ] Tools open help output successfully; versions recorded.
- [ ] Reputable service accounts set up manually if desired; no credentials committed.
- [ ] Only sanitized reports and reviewed indicators leave the guest.

Use the correct service name **VirusTotal**. Searching by file hash does not upload the file. New URL submissions can contact a destination and disclose identifiers; use existing reports first and skip submissions containing sensitive content.
