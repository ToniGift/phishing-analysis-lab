#!/usr/bin/env bash
# Acquisition only: run in the clean VirtualBox guest, then disconnect networking.
set -Eeuo pipefail
umask 077
if [[ "$(uname -s)" != Linux ]] || [[ "$(systemd-detect-virt)" != oracle ]]; then
    echo 'Refusing acquisition outside the Linux VirtualBox guest.' >&2
    exit 1
fi
revision=${1:?Supply the exact 40-character phishing_pot Git revision}
[[ "$revision" =~ ^[0-9a-f]{40}$ ]] || { echo 'Invalid revision' >&2; exit 1; }
private_root="$HOME/lab-private"
mkdir -p "$private_root/samples" "$private_root/results"
manifest="$private_root/acquisition.tsv"
set -o noclobber
printf 'case_id\tsource_path\trevision\tsha256\tsize_bytes\tacquired_at_utc\n' > "$manifest"
samples=(10 12 20 30 40 50 60 70 80 90 100 110)
index=0
for sample in "${samples[@]}"; do
    index=$((index + 1))
    printf -v case_id 'case-%02d' "$index"
    destination="$private_root/samples/$case_id.eml"
    [[ ! -e "$destination" && ! -e "$destination.download" ]] || { echo 'Evidence path already exists; refusing overwrite' >&2; exit 1; }
    source_path="email/sample-$sample.eml"
    curl --fail --location --retry 2 --max-time 120 --max-filesize 26214400 --silent --show-error \
        "https://raw.githubusercontent.com/rf-peixoto/phishing_pot/$revision/$source_path" \
        --output "$destination.download"
    mv -- "$destination.download" "$destination"
    chmod 400 "$destination"
    digest=$(sha256sum "$destination" | cut -d' ' -f1)
    bytes=$(stat -c '%s' "$destination")
    acquired=$(date -u +'%Y-%m-%dT%H:%M:%SZ')
    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$case_id" "$source_path" "$revision" "$digest" "$bytes" "$acquired" >> "$manifest"
    printf 'Acquired %s from %s; SHA256 %s\n' "$case_id" "$source_path" "$digest"
done
chmod 400 "$manifest"
echo 'ACQUISITION COMPLETE. Disconnect the VM network before parsing any sample.'
echo 'The collection is recipient-anonymized; these hashes identify collection bytes, not original transport copies.'
