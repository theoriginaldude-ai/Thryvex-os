#!/bin/bash
# Create a signed APT repository. usage: make-repo.sh <dir-with-debs> <repo-dir> <gpg-key-id>
set -euo pipefail
debs=$1 repo=$2 key=$3
mkdir -p "$repo/pool/main" "$repo/dists/nexora/main/binary-amd64"
cp "$debs"/*.deb "$repo/pool/main/"
cd "$repo"
apt-ftparchive --arch amd64 packages pool/main > dists/nexora/main/binary-amd64/Packages
gzip -9kf dists/nexora/main/binary-amd64/Packages
apt-ftparchive -o APT::FTPArchive::Release::Origin=Nexora -o APT::FTPArchive::Release::Suite=nexora \
  -o APT::FTPArchive::Release::Codename=nexora -o APT::FTPArchive::Release::Components=main \
  -o APT::FTPArchive::Release::Architectures="amd64 all" release dists/nexora > Release.tmp
mv Release.tmp dists/nexora/Release
gpg --batch --yes -u "$key" --clearsign -o dists/nexora/InRelease dists/nexora/Release
gpg --batch --yes -u "$key" -abs -o dists/nexora/Release.gpg dists/nexora/Release
gpg --export "$key" > nexora-archive-keyring.gpg
