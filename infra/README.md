# VM provisioning

These are setup tools for a clean guest, separate from the dependency-free email extractor. They do not download phishing evidence.

- `build_seed.py`: creates a NoCloud ISO containing the public repo payload, a generated local guest password, and the clean-guest bootstrap script. Requires `pycdlib`; refuses to write the password-bearing ISO inside the checkout or overwrite an existing seed/access file.
- `guest-bootstrap.sh`: installs guest tools and the Xfce desktop, acquires official PDF-tool source at a recorded Git revision and an official offline CyberChef release, copies the project, runs synthetic tests, and records tool versions. Its cloud-init caller powers the new guest off afterward.
- `build_project_iso.py`: packages an updated public checkout as a read-only transfer ISO. No private directory, samples, virtualenvs or credentials are included by the explicit file selection.
- `Start-Lab.ps1`: runs the read-only host isolation audit before opening the VM's GUI.
- `acquire_training_set.sh`: guest-only acquisition of twelve numbered collection messages at an explicit Git revision. It writes read-only evidence and a private SHA256/provenance manifest outside the checkout. It never parses or opens a message and does not determine case type; disconnect networking before reviewing the acquired evidence.

The host setup dependency is `pycdlib==1.23.0`, installed in `private/host-tools` for this build. It is not required for normal triage or tests. Keep all VM images, setup ISOs and the local access file outside the repository and outside synchronized storage. No Guest Additions, shared host directories, clipboard integration, or NAT port forwarding are needed.

The initial image was Canonical's Ubuntu 24.04 LTS AMD64 OVA from [the official cloud-image listing](https://cloud-images.ubuntu.com/noble/current/), build 20261213. Its SHA256 was checked against the official HTTPS-served `SHA256SUMS`:

```text
8245a6c648307366cec85a0df8bbdf68bb47c086e2996bd4aa3ce6ca8b8e49a3
```

The checksum comparison did not independently verify the GPG signature. Cloud images use cloud-init instead of an interactive ISO installer; the guest password is generated locally rather than supplied as a public default.

On this host the first two-vCPU boot stalled during RAID6 AVX benchmarking. [An upstream report](https://github.com/VirtualBox/virtualbox/issues/726) describes a similar Hyper-V/VirtualBox hang. The VM was changed to one vCPU with guest AVX/AVX2 disabled, leaving host Hyper-V settings unchanged. The configured resources are 3 GB RAM and a 32 GB dynamically allocated VDI disk.

Before evidence is acquired, detach the setup/transfer ISO, disable serial output, disable networking, take the powered-off `clean-tools-installed` snapshot, and run `python tools/check_vm.py`. The setup serial log is for clean provisioning and synthetic tests only; it must not capture real email evidence.
