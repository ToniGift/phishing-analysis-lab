#!/usr/bin/env bash
# Clean Ubuntu guest only. This script never acquires real phishing samples.
set -Eeuo pipefail
trap 'echo "LAB_BOOTSTRAP_FAILED line=${LINENO}"' ERR
export DEBIAN_FRONTEND=noninteractive
exec > >(tee -a /var/log/phishing-lab-bootstrap.log /dev/ttyS0) 2>&1
echo LAB_BOOTSTRAP_STARTED
apt-get update
apt-get install -y --no-install-recommends python3 python3-venv python3-pip git file libimage-exiftool-perl nano curl ca-certificates unzip xfce4 lightdm lightdm-gtk-greeter xserver-xorg xinit dbus-x11 mousepad epiphany-browser xterm fonts-dejavu-core
systemctl disable --now ssh.service ssh.socket 2>/dev/null || true
systemctl disable systemd-networkd-wait-online.service
python3 -m venv /opt/phishing-lab-tools
/opt/phishing-lab-tools/bin/python -m pip install oletools
install -d -m 755 /opt/pdf-tools /opt/cyberchef
pdf_revision=$(git ls-remote https://github.com/DidierStevens/DidierStevensSuite.git HEAD | cut -f1)
test "${#pdf_revision}" -eq 40
for tool in pdfid.py pdf-parser.py; do
    curl --fail --location --retry 3 "https://raw.githubusercontent.com/DidierStevens/DidierStevensSuite/${pdf_revision}/${tool}" --output "/opt/pdf-tools/${tool}"
done
printf '%s\n' "$pdf_revision" > /opt/pdf-tools/upstream-revision.txt
python3 - <<'PY'
import io, json, pathlib, urllib.request, zipfile
request = urllib.request.Request('https://api.github.com/repos/gchq/CyberChef/releases/latest', headers={'User-Agent': 'Phishing-Analysis-Lab-Setup'})
release = json.load(urllib.request.urlopen(request, timeout=60))
assets = [a for a in release['assets'] if a['name'].lower().endswith('.zip') and a['name'].startswith('CyberChef_')]
if len(assets) != 1:
    raise RuntimeError('Expected one official CyberChef release ZIP')
data = urllib.request.urlopen(assets[0]['browser_download_url'], timeout=180).read()
root = pathlib.Path('/opt/cyberchef').resolve()
with zipfile.ZipFile(io.BytesIO(data)) as archive:
    for member in archive.infolist():
        if not (root / member.filename).resolve().is_relative_to(root):
            raise RuntimeError('Unsafe release archive path')
    archive.extractall(root)
(root / 'release.json').write_text(json.dumps({'tag': release['tag_name'], 'source': assets[0]['browser_download_url']}, indent=2))
PY
install -d -o analyst -g analyst -m 700 /home/analyst/lab-private /home/analyst/lab-private/samples /home/analyst/lab-private/results
install -d -o analyst -g analyst -m 755 /home/analyst/phishing-analysis-lab
tar -xzf /opt/lab-payload.tar.gz -C /home/analyst/phishing-analysis-lab
chown -R analyst:analyst /home/analyst/phishing-analysis-lab
printf '\nexport PATH="/opt/phishing-lab-tools/bin:$PATH"\n' >> /home/analyst/.bashrc
cat > /etc/profile.d/phishing-lab.sh <<'PROFILE'
export PATH="/opt/phishing-lab-tools/bin:$PATH"
PROFILE
cd /home/analyst/phishing-analysis-lab
echo LAB_UNIT_TESTS_STARTED
runuser -u analyst -- python3 -m unittest discover -s tests -v
echo LAB_CLI_TESTS_STARTED
runuser -u analyst -- python3 tools/smoke_test.py
echo LAB_TOOLS_VERIFY_STARTED
file --version | head -n 1
exiftool -ver
/opt/phishing-lab-tools/bin/olevba --help >/dev/null
python3 /opt/pdf-tools/pdfid.py --help >/dev/null
python3 /opt/pdf-tools/pdf-parser.py --help >/dev/null
python3 --version
dpkg-query -W file libimage-exiftool-perl xfce4 lightdm epiphany-browser
/opt/phishing-lab-tools/bin/python -m pip freeze > /home/analyst/lab-private/results/tool-versions.txt
systemctl set-default graphical.target
install -d -o analyst -g analyst /home/analyst/Desktop
cat > /home/analyst/Desktop/START-HERE.txt <<'START'
Phishing Analysis Lab
Repository: /home/analyst/phishing-analysis-lab
Private samples: /home/analyst/lab-private/samples (guest only)
Tools: /opt/phishing-lab-tools/bin, /opt/pdf-tools, /opt/cyberchef

Open a terminal, then:
cd ~/phishing-analysis-lab
python3 tools/smoke_test.py

Before real evidence: verify the host has disconnected the VM's network,
disabled serial logging, and detached the setup ISO. Read docs/first-case.md.
Do not open destinations or enable macros. No live evidence is installed.
START
chown -R analyst:analyst /home/analyst/Desktop
echo LAB_BOOTSTRAP_SUCCESS
