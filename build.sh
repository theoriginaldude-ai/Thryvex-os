#!/bin/bash
# Build nexora.img. Run as root on Debian 13, or: ./scripts/docker-build.sh
set -euo pipefail
cd "$(dirname "$0")"
LS_VER=1.19.0
LS_SHA=f2cc2d1f8a2542799576e4c1cc61ed1f35c6a7dba2f375870e8500eab6fbfe66
grep -q '^VERSION_CODENAME=trixie' /etc/os-release || { echo "build needs Debian 13 (trixie)"; exit 1; }
[ "$(id -u)" = 0 ] || { echo "run as root"; exit 1; }

apt-get update
apt-get install -y --no-install-recommends live-build curl ca-certificates librsvg2-bin dpkg-dev

# Official LocalSend release, pinned by checksum.
mkdir -p cache/dl config/packages.chroot out
curl -fsSL -o cache/dl/localsend.deb \
  "https://github.com/localsend/localsend/releases/download/v$LS_VER/LocalSend-$LS_VER-linux-x86-64.deb"
echo "$LS_SHA  cache/dl/localsend.deb" | sha256sum -c -
ver=$(dpkg-deb -f cache/dl/localsend.deb Version)
rm -f config/packages.chroot/*.deb
cp cache/dl/localsend.deb "config/packages.chroot/localsend_${ver}_amd64.deb"

mkdir -p packages/nexora-desktop/usr/share/nexora
rsvg-convert scripts/wallpaper.svg -o packages/nexora-desktop/usr/share/nexora/wallpaper.png
./scripts/build-debs.sh config/packages.chroot

lb clean
lb config
lb build
img=$(ls -1 live-image-amd64*.iso | head -1)
mv "$img" out/nexora.img
( cd out && sha256sum nexora.img > nexora.img.sha256 )
ls -lh out/
