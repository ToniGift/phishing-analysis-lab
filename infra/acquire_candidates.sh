#!/usr/bin/env bash
# Guest-only supplemental collection. No message parsing or attachment extraction.
set -Eeuo pipefail
umask 077
if [[ "$(uname -s)" != Linux ]] || [[ "$(systemd-detect-virt)" != oracle ]]; then
    echo 'Refusing acquisition outside the Linux VirtualBox guest.' >&2
    exit 1
fi
revision=${1:?Supply the exact source Git revision}
shift
[[ "$revision" =~ ^[0-9a-f]{40}$ && "$#" -gt 0 ]] || { echo 'Revision and numeric sample IDs required' >&2; exit 1; }
for sample in "$@"; do
    [[ "$sample" =~ ^[1-9][0-9]*$ ]] || { echo 'Invalid sample ID' >&2; exit 1; }
done
private_root="$HOME/lab-private"
mkdir -p "$private_root/candidates"
manifest="$private_root/candidate-acquisition.tsv"
set -o noclobber
printf 'candidate\tsource_path\trevision\tsha256\tsize_bytes\tacquired_at_utc\n' > "$manifest"
for sample in "$@"; do
    destination="$private_root/candidates/sample-$sample.eml"
    [[ ! -e "$destination" && ! -e "$destination.download" ]] || { echo 'Refusing evidence overwrite' >&2; exit 1; }
    source_path="email/sample-$sample.eml"
    curl --fail --location --retry 2 --max-time 120 --max-filesize 26214400 --silent --show-error \
        "https://raw.githubusercontent.com/rf-peixoto/phishing_pot/$revision/$source_path" \
        --output "$destination.download"
    mv -- "$destination.download" "$destination"
    chmod 400 "$destination"
    digest=$(sha256sum "$destination" | cut -d' ' -f1)
    bytes=$(stat -c '%s' "$destination")
    acquired=$(date -u +'%Y-%m-%dT%H:%M:%SZ')
    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "sample-$sample" "$source_path" "$revision" "$digest" "$bytes" "$acquired" >> "$manifest"
    printf 'Acquired sample-%s; bytes=%s; SHA256=%s\n' "$sample" "$bytes" "$digest"
done
chmod 400 "$manifest"
echo 'CANDIDATE ACQUISITION COMPLETE. Disconnect networking before analysis.'
