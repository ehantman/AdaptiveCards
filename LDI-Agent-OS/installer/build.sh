#!/usr/bin/env bash
# LDI Agent OS — MSI build script (Linux host)
#
# Requires: wixl, wixl-heat (apt: wixl), msitools (apt: msitools).
# Output:   build/LDI-Agent-OS-<version>.msi
# Tested:   wixl 0.103 / msitools 0.103 on Ubuntu 24.04.
#
# Conventions:
# - INSTALLFOLDER default: %LOCALAPPDATA%\LDI-Agent-OS (per-user, no UAC)
# - UpgradeCode is pinned in wxs/main.wxs (UUIDv5 of ldiconnect.com/LDI-Agent-OS)
# - ProductCode is auto-generated each build (Product/@Id="*")

set -euo pipefail

VERSION="0.1.0"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
PAYLOAD="$HERE/payload"
WXS="$HERE/wxs"
BUILD="$HERE/build"
MSI="$BUILD/LDI-Agent-OS-${VERSION}.msi"

command -v wixl >/dev/null      || { echo "wixl not found. Install with: sudo apt-get install wixl msitools"; exit 1; }
command -v wixl-heat >/dev/null || { echo "wixl-heat not found. Install with: sudo apt-get install wixl"; exit 1; }
command -v msiinfo >/dev/null   || { echo "msiinfo not found. Install with: sudo apt-get install msitools"; exit 1; }

echo "==> staging payload from $ROOT"
rm -rf "$PAYLOAD"
mkdir -p "$PAYLOAD" "$BUILD"
# Copy everything from LDI-Agent-OS/ except the installer/ folder.
( cd "$ROOT" && find . -mindepth 1 -maxdepth 1 ! -name installer -exec cp -r {} "$PAYLOAD/" \; )

echo "==> harvesting payload into wxs/payload.wxs"
( cd "$HERE" && find payload -type f | sort | wixl-heat \
    --directory-ref INSTALLFOLDER \
    --component-group LDIPayload \
    --var var.PayloadDir \
    -p 'payload/' \
    --win64 \
    > wxs/payload.wxs )

echo "==> building $MSI"
( cd "$HERE" && wixl -v \
    -D PayloadDir=payload \
    -D Win64=yes \
    -a x64 \
    -o "$MSI" \
    wxs/main.wxs wxs/payload.wxs )

if [[ ! -s "$MSI" ]]; then
  echo "ERROR: MSI was not produced."; exit 1
fi

echo "==> sha256"
( cd "$BUILD" && sha256sum "$(basename "$MSI")" | tee "$(basename "$MSI").sha256" )

echo "==> summary"
msiinfo suminfo "$MSI"
echo "files in MSI: $(( $(msiinfo export "$MSI" File | wc -l) - 3 ))"

echo "==> done: $MSI"
