# Launch only after the read-only isolation audit succeeds.
[CmdletBinding()]
param([string]$Name = 'Phishing-Analysis-Lab')
$ErrorActionPreference = 'Stop'
$labCheckout = Split-Path -Parent $PSScriptRoot
python (Join-Path $labCheckout 'tools\check_vm.py') --name $Name
if ($LASTEXITCODE -ne 0) { throw 'VM isolation audit failed. Resolve the listed settings before starting the lab.' }
$labVBoxPath = Join-Path $env:ProgramFiles 'Oracle\VirtualBox\VBoxManage.exe'
& $labVBoxPath startvm $Name --type gui
if ($LASTEXITCODE -ne 0) { throw 'VirtualBox could not start the lab. Check whether it is already running.' }
