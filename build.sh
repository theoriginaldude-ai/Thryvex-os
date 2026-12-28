#!/bin/bash
# Build thryvex.img. Run as root on Debian 13, or: ./scripts/docker-build.sh
set -euo pipefail
cd "$(dirname "$0")"
LS_VER=1.19.0
LS_SHA=f2cc2d1f8a2542799576e4c1cc61ed1f35c6a7dba2f375870e8500eab6fbfe66
grep -q '^VERSION_CODENAME=trixie' /etc/os-release || { echo "build needs Debian 13 (trixie)"; exit 1; }
[ "$(id -u)" = 0 ] || { echo "run as root"; exit 1; }

apt-get update
apt-get install -y --no-install-recommends live-build curl ca-certificates librsvg2-bin dpkg-dev xorriso fonts-dejavu-core

# Official LocalSend release, pinned by checksum.
mkdir -p cache/dl config/packages.chroot out
curl -fsSL -o cache/dl/localsend.deb \
  "https://github.com/localsend/localsend/releases/download/v$LS_VER/LocalSend-$LS_VER-linux-x86-64.deb"
echo "$LS_SHA  cache/dl/localsend.deb" | sha256sum -c -
ver=$(dpkg-deb -f cache/dl/localsend.deb Version)
rm -f config/packages.chroot/*.deb
cp cache/dl/localsend.deb "config/packages.chroot/localsend_${ver}_amd64.deb"

mkdir -p packages/thryvex-desktop/usr/share/thryvex
rsvg-convert scripts/wallpaper.svg -o packages/thryvex-desktop/usr/share/thryvex/wallpaper.png
./scripts/build-debs.sh config/packages.chroot

# GRUB packages for the installer (the two conflict, so they are carried, not preinstalled).
# Fixed file names mean a rebuild overwrites the previous download.
grubdir=config/includes.chroot_after_packages/usr/share/thryvex/grub
for pair in bios:grub-pc efi:grub-efi-amd64; do
  fresh=$(mktemp -d)
  chmod 755 "$fresh"
  ( cd "$fresh" && apt-get download "${pair#*:}" )
  mkdir -p "$grubdir/${pair%:*}"
  cp "$fresh"/*.deb "$grubdir/${pair%:*}/grub.deb"
done

lb clean
lb config
lb build

# Prove each bootloader installs inside the built system with no package sources at all.
for kind in bios efi; do
  chroot chroot sh -c "apt-get -s -o Dir::Etc::SourceList=/dev/null -o Dir::Etc::SourceParts=/dev/null \
    install /usr/share/thryvex/grub/$kind/*.deb" | grep '^Inst grub'
done
img=$(ls -1 live-image-amd64*.iso | head -1)
# Our own boot menu artwork, keeping both BIOS and UEFI boot records.
rsvg-convert -w 640 -h 480 scripts/splash.svg -o cache/splash-bios.png
rsvg-convert -w 800 -h 600 scripts/splash.svg -o cache/splash-efi.png
branded=$(mktemp -d out/branded.XXXXXX)
xorriso -indev "$img" -outdev "$branded/thryvex.img" -boot_image any replay \
  -map cache/splash-bios.png /isolinux/splash.png -map cache/splash-efi.png /boot/grub/splash.png
mv -f "$branded/thryvex.img" out/thryvex.img
rmdir "$branded"
( cd out && sha256sum thryvex.img > thryvex.img.sha256 )
ls -lh out/
