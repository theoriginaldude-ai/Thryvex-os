#!/bin/bash
# Build every package in packages/ into the directory given.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
out=$(mkdir -p "$1" && cd "$1" && pwd)
for dir in "$root"/packages/*/; do
  name=$(basename "$dir")
  ver=$(sed -n 's/^Version: //p' "$dir/DEBIAN/control")
  dpkg-deb --root-owner-group --build "$dir" "$out/${name}_${ver}_all.deb" >/dev/null
  echo "built ${name}_${ver}_all.deb"
done
