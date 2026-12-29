<p align="center"><img src="packages/thryvex-base/etc/calamares/branding/thryvex/logo.svg" width="96" alt="Thryvex OS logo"></p>

# Thryvex OS

A lightweight, dark-themed desktop Linux built on **Debian 13 "trixie"**, with security tools you install on demand.
It is an early preview (v0.1): try it in a virtual machine, not on a computer whose data you need.

![Desktop](docs/screenshots/desktop.png)

## Features
- **Light desktop:** labwc (Wayland), a floating panel, app launcher, notifications, lock screen and four workspaces. 365 MiB used at idle in the build 3 test (QEMU, 2 vCPU, about 2 GiB RAM).
- **File Explorer and Recycle Bin** pinned to the desktop. The icons cannot be removed. *(New in build 4.)*
- **Graphical installer** (Calamares) with a dark Thryvex theme. *(Installation to disk is not yet tested.)*
- **NexShare:** file sharing through [LocalSend](https://github.com/localsend/localsend), unmodified, with a Bluetooth option.
- **CyberDeck:** install security tools one by one from Debian. Use them only on systems you own or are authorised to test.
- **Secure defaults:** incoming connections blocked by firewall, automatic security updates.
- **Plain Debian underneath:** APT and `.deb` packages work as usual.

## Screenshots
Taken by the automated boot test of build 3, except where noted.

| File manager | CyberDeck |
|---|---|
| ![Files](docs/screenshots/files.png) | ![CyberDeck](docs/screenshots/cyberdeck.png) |
| **NexShare (LocalSend)** | **Terminal** |
| ![NexShare](docs/screenshots/nexshare.png) | ![Terminal](docs/screenshots/terminal.png) |
| **Boot menu** | **Installer theme** (preview rendered on Ubuntu, not on Thryvex) |
| ![Boot menu](docs/screenshots/boot-menu.png) | ![Installer](docs/screenshots/installer-preview.png) |

## Get it
Download `thryvex.img` from [Releases](../../releases). A release marked **Pre-release** did not pass the boot test.
Then follow the [installation guide](docs/INSTALL.md).

## Documentation
- [Installation guide](docs/INSTALL.md)
- [What has been tested](docs/TESTING.md)
- [Status and roadmap](docs/STATUS.md)
- [Architecture](docs/ARCHITECTURE.md), [NexShare](docs/NEXSHARE.md), [memory use](docs/RAM-BUDGET.md)

## Build it yourself
`sudo ./scripts/docker-build.sh` on any Linux with Docker writes `out/thryvex.img`.
Pushing code to `main` builds, boot-tests and publishes it with GitHub Actions.

## License
See [LICENSE](LICENSE). Bundled software keeps its own license.
