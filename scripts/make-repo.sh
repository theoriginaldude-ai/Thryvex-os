#!/bin/bash
# Create a signed APT repository. usage: make-repo.sh <dir-with-debs> <repo-dir> <gpg-key-id>
set -euo pipefail
debs=$1 repo=$2 key=$3
mkdir -p "$repo/pool/main" "$repo/dists/thryvex/main/binary-amd64"
cp "$debs"/*.deb "$repo/pool/main/"
cd "$repo"
apt-ftparchive --arch amd64 packages pool/main > dists/thryvex/main/binary-amd64/Packages
gzip -9kf dists/thryvex/main/binary-amd64/Packages
apt-ftparchive -o APT::FTPArchive::Release::Origin=Thryvex -o APT::FTPArchive::Release::Suite=thryvex \
  -o APT::FTPArchive::Release::Codename=thryvex -o APT::FTPArchive::Release::Components=main \
  -o APT::FTPArchive::Release::Architectures="amd64 all" release dists/thryvex > Release.tmp
mv Release.tmp dists/thryvex/Release
gpg --batch --yes -u "$key" --clearsign -o dists/thryvex/InRelease dists/thryvex/Release
gpg --batch --yes -u "$key" -abs -o dists/thryvex/Release.gpg dists/thryvex/Release
gpg --export "$key" > thryvex-archive-keyring.gpg
