# Thryvex OS

A lightweight desktop distribution built on Debian 13 "trixie". Name and branding are placeholders you can change.

## Get the image
- **GitHub Actions**: push to `main` (or run the `build-image` workflow). The release page gets `thryvex.img`.
- **Any Linux with Docker**: `sudo ./scripts/docker-build.sh` writes `out/thryvex.img`.

## Use it
- USB stick: `sudo dd if=thryvex.img of=/dev/sdX bs=4M status=progress conv=fsync` (erases the stick).
- VirtualBox: `VBoxManage convertfromraw thryvex.img thryvex.vdi`, or rename a copy to `.iso` and attach as optical disk.
- VMware: rename a copy to `.iso` and attach as CD/DVD.

Shortcuts: Super+Space apps, Super+Enter terminal, Super+E files, Super+L lock, Super+1..4 workspaces.

See `docs/STATUS.md` for what works and what does not.
