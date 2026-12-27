#!/bin/sh
# Build on any Linux with Docker.
cd "$(dirname "$0")/.." && exec docker run --rm --privileged -v "$PWD:/src" -w /src debian:trixie ./build.sh
